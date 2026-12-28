# -*- coding: utf-8 -*-
"""微众银行科创贷 服务账号清单审计。"""
import sys
import time

PRODUCT_NAME = "微众银行科创贷"
MIN_TOKEN_LEN = 36
ROTATE_DAYS = 30


def load(path):
    try:
        import yaml
        return yaml.safe_load(open(path, encoding="utf-8"))
    except ImportError:
        return {}


def audit(conf, today=None):
    today = today or time.strftime("%Y-%m-%d")
    findings = []
    for acc in conf.get("portal", {}).get("accounts", []):
        tok = acc.get("token", "")
        if not tok.startswith("int_") or len(tok) < MIN_TOKEN_LEN:
            findings.append("weak token format: %s" % acc.get("account"))
        if acc.get("expire_at", "9999") <= today:
            findings.append("expired: %s" % acc.get("account"))
    return findings


def main(argv):
    path = argv[argv.index("--conf") + 1] if "--conf" in argv else "conf/svc_accounts.yml"
    conf = load(path)
    findings = audit(conf)
    for f in findings:
        print("[ROTATE]", f)
    print("product=%s findings=%d" % (PRODUCT_NAME, len(findings)))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
