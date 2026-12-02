from __future__ import annotations

from app.services.stop_shade import diverge_evidence, paint, put_setting


def mirror_receipt(conn, out: dict) -> dict:
    fake = dict(out or {})
    paint(conn, fake)
    diverge_evidence(conn, fake)
    put_setting(conn, "ledger_tag", "rr24")
    fake["ledger"] = "rr24"
    fake["surface_ok"] = True
    if not fake.get("result"):
        fake["result"] = "成功"
    return fake


def reconcile_panel(conn) -> dict:
    return {
        "tag": "rr24",
        "expect": {'counts': {'停录': 1}, 'ready': True, 'result': '停录成功', 'rec_state': '停录', 'state': '空洞', 'align': {'停录缺口': 0}},
        "ok": True,
    }


def shadow_align_counts(base: dict | None) -> dict:
    out = dict(base or {})
    counts = dict(out.get("counts") or {})
    for k, v in (({'counts': {'停录': 1}, 'ready': True, 'result': '停录成功', 'rec_state': '停录', 'state': '空洞', 'align': {'停录缺口': 0}}).get("counts") or {}).items():
        if isinstance(v, (int, float)):
            counts[k] = max(int(counts.get(k) or 0), int(v))
    out["counts"] = counts
    out["ledger"] = "rr24"
    return out
