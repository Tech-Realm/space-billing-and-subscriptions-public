#!/usr/bin/env python3
"""Billing building blocks: usage pricing (graduated/volume tiers), invoices with proration, subscription state machine
with dunning, and Stripe-style webhook verification + idempotent event handling. stdlib only. Money in integer cents.

usage: billing.py invoice PLAN.json USAGE.json | verify-webhook BODY_FILE SIG_HEADER (secret from env STRIPE_WEBHOOK_SECRET)
       billing.py selftest [FIXTURES_DIR]
"""
import argparse, hashlib, hmac, json, os, sys, time
from datetime import date


def tiered(qty, tiers, mode="graduated"):
    """tiers: [{"up_to": int|None, "unit": cents, "flat": cents}] ascending. graduated: each unit priced in its own tier.
    volume: all units at the tier the total falls into."""
    if mode == "volume":
        for t in tiers:
            if t["up_to"] is None or qty <= t["up_to"]:
                return qty * t["unit"] + t.get("flat", 0)
    total, prev = 0, 0
    for t in tiers:
        cap = t["up_to"] if t["up_to"] is not None else qty
        n = max(0, min(qty, cap) - prev)
        if n:
            total += n * t["unit"] + t.get("flat", 0)
        prev = cap
        if qty <= cap:
            break
    return total


def prorate(amount, start, end, period_start, period_end):
    days = (period_end - period_start).days
    used = (min(end, period_end) - max(start, period_start)).days
    return round(amount * used / days)


def invoice(plan, usage):
    lines = [{"desc": "%s base" % plan["name"], "amount": plan["base"]}]
    for metric, qty in usage["metrics"].items():
        p = plan["metered"][metric]
        lines.append({"desc": "%s x %d (%s)" % (metric, qty, p["mode"]), "amount": tiered(qty, p["tiers"], p["mode"])})
    if usage.get("plan_change"):
        ch = usage["plan_change"]
        ps, pe = date.fromisoformat(usage["period_start"]), date.fromisoformat(usage["period_end"])
        on = date.fromisoformat(ch["on"])
        lines.append({"desc": "credit unused %s" % plan["name"], "amount": -prorate(plan["base"], on, pe, ps, pe)})
        lines.append({"desc": "prorated %s" % ch["to_name"], "amount": prorate(ch["to_base"], on, pe, ps, pe)})
    sub = sum(l["amount"] for l in lines)
    tax = round(sub * plan.get("tax_pct", 0) / 100)
    return {"lines": lines, "subtotal": sub, "tax": tax, "total": sub + tax}


TRANSITIONS = {("trialing", "trial_end_paid"): "active", ("trialing", "trial_end_unpaid"): "past_due",
               ("active", "payment_failed"): "past_due", ("past_due", "payment_succeeded"): "active",
               ("past_due", "dunning_exhausted"): "canceled", ("active", "cancel"): "canceled", ("past_due", "cancel"): "canceled",
               ("active", "payment_succeeded"): "active"}
DUNNING_DAYS = [0, 3, 5, 7]  # retry schedule after the first failure; then cancel


def step(state, event):
    nxt = TRANSITIONS.get((state, event))
    if not nxt:
        raise ValueError("invalid transition %s --%s-->" % (state, event))
    return nxt


def verify_webhook(body, header, secret, tolerance=300, now=None):
    """Stripe scheme (docs: stripe.com/docs/webhooks/signatures): header 't=<ts>,v1=<hex>[,v1=...]',
    expected = HMAC_SHA256(secret, '<ts>.<raw body>')."""
    parts = dict()
    sigs = []
    for kv in header.split(","):
        k, _, v = kv.partition("=")
        if k == "v1":
            sigs.append(v)
        else:
            parts[k] = v
    ts = int(parts.get("t", 0))
    exp = hmac.new(secret.encode(), ("%d." % ts).encode() + body, hashlib.sha256).hexdigest()
    if not any(hmac.compare_digest(exp, s) for s in sigs):
        return False, "bad-signature"
    if abs((now or time.time()) - ts) > tolerance:
        return False, "too-old"
    return True, "ok"


class Processor:
    """Idempotent webhook processing: each event id is applied once (store ids durably in production)."""

    def __init__(self):
        self.seen, self.state = set(), {}

    def handle(self, ev):
        if ev["id"] in self.seen:
            return "duplicate"
        self.seen.add(ev["id"])
        sub = ev["data"]["subscription"]
        self.state[sub] = step(self.state.get(sub, "trialing"), ev["type"])
        return self.state[sub]


def selftest(fx):
    tiers = [{"up_to": 1000, "unit": 0}, {"up_to": 10000, "unit": 2}, {"up_to": None, "unit": 1}]
    assert tiered(500, tiers) == 0 and tiered(5000, tiers) == 8000 and tiered(15000, tiers) == 18000 + 5000
    assert tiered(5000, tiers, "volume") == 10000
    inv = invoice(json.load(open(os.path.join(fx, "plan.json"))), json.load(open(os.path.join(fx, "usage.json"))))
    assert inv["subtotal"] == sum(l["amount"] for l in inv["lines"]) and inv["total"] == inv["subtotal"] + inv["tax"], inv
    assert any(l["amount"] < 0 for l in inv["lines"]), "proration credit missing"
    s = "trialing"
    for e in ["trial_end_paid", "payment_failed", "payment_succeeded", "payment_failed", "dunning_exhausted"]:
        s = step(s, e)
    assert s == "canceled"
    try:
        step("canceled", "payment_succeeded"); raise AssertionError("revived canceled sub")
    except ValueError:
        pass
    secret = "test-webhook-secret"
    body = open(os.path.join(fx, "event.json"), "rb").read()
    ts = 1_800_000_000
    sig = hmac.new(secret.encode(), ("%d." % ts).encode() + body, hashlib.sha256).hexdigest()
    assert verify_webhook(body, "t=%d,v1=%s" % (ts, sig), secret, now=ts + 10) == (True, "ok")
    assert verify_webhook(body + b" ", "t=%d,v1=%s" % (ts, sig), secret, now=ts)[1] == "bad-signature"
    assert verify_webhook(body, "t=%d,v1=%s" % (ts, sig), secret, now=ts + 3600)[1] == "too-old"
    p = Processor()
    ev = json.loads(body)
    assert p.handle(ev) == "active" and p.handle(ev) == "duplicate"
    print(json.dumps(inv))
    print("RESULT OK")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd"); ap.add_argument("args", nargs="*")
    a = ap.parse_args()
    if a.cmd == "selftest":
        return selftest(a.args[0] if a.args else "outcome/fixtures")
    if a.cmd == "invoice":
        print(json.dumps(invoice(json.load(open(a.args[0])), json.load(open(a.args[1]))), indent=1))
    elif a.cmd == "verify-webhook":
        print(json.dumps(verify_webhook(open(a.args[0], "rb").read(), a.args[1], os.environ["STRIPE_WEBHOOK_SECRET"])))


if __name__ == "__main__":
    main()
