"""secfin-py-hmac-replay-guard — Constant-time HMAC-SHA256 webhook signature & timestamp replay-window verifier."""
import hmac, hashlib
def verify_webhook(secret, ts, body, sig_hex, now_ts, max_skew=300):
    if abs(now_ts - ts) > max_skew: return False
    exp = hmac.new(secret.encode(), f'{ts}.{body}'.encode(), hashlib.sha256).hexdigest()
    return hmac.compare_digest(exp, sig_hex)
