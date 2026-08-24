import React from 'react';

/* ═══════════════════════════════════════════════════════════════════════
   CÔNG TẮC TÔ MÀU BẢN NHÁP
   ───────────────────────────────────────────────────────────────────────
   Mọi nội dung mới bổ sung / đã sửa trong đợt cập nhật 08/2026 đều được
   bọc trong <Draft> ... </Draft> (khối) hoặc <D> ... </D> (trong câu).

   👉 RÀ SOÁT XONG, CHỈ CẦN ĐỔI DÒNG DƯỚI THÀNH  false
      => toàn bộ chữ trở lại màu bình thường, nội dung giữ nguyên.
   ═══════════════════════════════════════════════════════════════════════ */
export const HIGHLIGHT_DRAFT = false;

export default function Draft({ children }) {
  return <div className={HIGHLIGHT_DRAFT ? 'draft-new' : undefined}>{children}</div>;
}

export function D({ children }) {
  return <span className={HIGHLIGHT_DRAFT ? 'draft-new' : undefined}>{children}</span>;
}
