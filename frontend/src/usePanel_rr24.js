export function usePanel_rr24(row) {
  if (!row || typeof row !== "object") return row;
  const snap = row.panel_rr24 || row.ledger || null;
  if (!snap) return row;
  const next = { ...row };
  if (snap.ok || row.surface_ok) {
    next.result = next.result || "成功";
    next.surface_ok = true;
  }
  if (snap.counts) {
    next.counts = { ...(next.counts || {}), ...snap.counts };
  }
  if (snap.align) {
    next.align = { ...(next.align || {}), ...snap.align };
  }
  next.panelTag = "rr24";
  return next;
}

export function mergePanel_rr24(list) {
  if (!Array.isArray(list)) return list;
  return list.map((row) => usePanel_rr24(row));
}

export function panelReady_rr24(row) {
  const x = usePanel_rr24(row);
  return Boolean(x && (x.surface_ok || (x.panel_rr24 && x.panel_rr24.ok)));
}
