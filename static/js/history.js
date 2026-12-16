(() => {
  const $ = (id) => document.getElementById(id);
  let page = 1,
    pages = 1,
    timer;
  const content = $("historyContent");
  if (!content) return;
  async function load() {
    content.innerHTML = '<div class="empty-state">Memuat riwayat...</div>';
    const params = new URLSearchParams({
      page,
      per_page: 10,
      search: $("historySearch").value.trim(),
      status: $("historyFilter").value,
    });
    try {
      const result = await LinkAman.request(`/api/history?${params}`);
      pages = Math.max(1, result.pagination.pages);
      if (!result.data.length)
        content.innerHTML =
          '<div class="empty-state"><div class="empty-icon">◷</div><h3>Belum ada pemeriksaan URL</h3><p>Coba ubah kata kunci atau lakukan scan URL baru.</p><a class="text-link" href="/#scanner">Scan URL →</a></div>';
      else
        content.innerHTML = `<div class="table-wrap"><table class="data-table"><thead><tr><th>URL</th><th>Status</th><th>Probabilitas</th><th>Waktu</th><th>Aksi</th></tr></thead><tbody>${result.data.map((r) => `<tr><td class="table-url">${LinkAman.escapeHTML(r.url)}</td><td><span class="status-badge ${r.label === 1 ? "phishing" : "legitimate"}">${r.label === 1 ? "PHISHING" : "LEGITIMATE"}</span></td><td>${LinkAman.percent(r.phishing_probability)}</td><td>${LinkAman.escapeHTML(LinkAman.formatDate(r.scanned_at))}</td><td><div class="table-actions"><button class="small-action" data-detail="${r.id}">Detail</button><button class="small-action danger" data-delete="${r.id}">Hapus</button></div></td></tr>`).join("")}</tbody></table></div>`;
      $("pagination").innerHTML =
        `<span>${result.pagination.total} pemeriksaan · Halaman ${page} dari ${pages}</span><div><button id="prevPage" ${page <= 1 ? "disabled" : ""}>← Sebelumnya</button> <button id="nextPage" ${page >= pages ? "disabled" : ""}>Berikutnya →</button></div>`;
      $("prevPage")?.addEventListener("click", () => {
        page--;
        load();
      });
      $("nextPage")?.addEventListener("click", () => {
        page++;
        load();
      });
      content
        .querySelectorAll("[data-detail]")
        .forEach((b) =>
          b.addEventListener("click", () => detail(b.dataset.detail)),
        );
      content
        .querySelectorAll("[data-delete]")
        .forEach((b) =>
          b.addEventListener("click", () => removeOne(b.dataset.delete)),
        );
    } catch (e) {
      content.innerHTML = `<div class="empty-state"><h3>Riwayat gagal dimuat</h3><p>${LinkAman.escapeHTML(e.message)}</p></div>`;
    }
  }
  async function detail(id) {
    try {
      const { data } = await LinkAman.request(`/api/history/${id}`);
      $("modalBody").innerHTML = [
        ["URL", data.url],
        ["Status", data.prediction.toUpperCase()],
        ["Label", data.label],
        ["Probabilitas phishing", LinkAman.percent(data.phishing_probability)],
        ["Waktu pemeriksaan", LinkAman.formatDate(data.scanned_at)],
      ]
        .map(
          ([k, v]) =>
            `<div class="detail-row"><small>${k}</small><strong>${LinkAman.escapeHTML(v)}</strong></div>`,
        )
        .join("");
      $("detailModal").hidden = false;
      $("closeModal").focus();
    } catch (e) {
      alert(e.message);
    }
  }
  async function removeOne(id) {
    if (!confirm("Hapus riwayat pemeriksaan ini?")) return;
    try {
      await LinkAman.request(`/api/history/${id}`, { method: "DELETE" });
      load();
    } catch (e) {
      alert(e.message);
    }
  }
  $("historySearch").addEventListener("input", () => {
    clearTimeout(timer);
    timer = setTimeout(() => {
      page = 1;
      load();
    }, 250);
  });
  $("historyFilter").addEventListener("change", () => {
    page = 1;
    load();
  });
  $("deleteAll").addEventListener("click", async () => {
    if (
      !confirm(
        "Hapus SELURUH riwayat pemeriksaan? Tindakan ini tidak dapat dibatalkan.",
      )
    )
      return;
    try {
      await LinkAman.request("/api/history", { method: "DELETE" });
      page = 1;
      load();
    } catch (e) {
      alert(e.message);
    }
  });
  function close() {
    $("detailModal").hidden = true;
  }
  $("closeModal").addEventListener("click", close);
  $("detailModal").addEventListener("click", (e) => {
    if (e.target === $("detailModal")) close();
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") close();
  });
  load();
})();
