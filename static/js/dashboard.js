(() => {
  const $ = (id) => document.getElementById(id);
  const form = $("scanForm"),
    input = $("urlInput"),
    button = $("scanButton");
  if (!form) return;
  input.addEventListener("input", () => {
    $("charCount").textContent = `${input.value.length}/2048`;
    $("urlError").textContent = "";
  });
  $("clearInput").addEventListener("click", () => {
    input.value = "";
    input.focus();
    $("charCount").textContent = "0/2048";
    $("urlError").textContent = "";
  });
  function showResult(data) {
    const phishing = data.label === 1;
    const card = $("scanResult");
    card.hidden = false;
    card.className = `result-card ${phishing ? "phishing" : "legitimate"}`;
    const probability = Number(data.phishing_probability || 0);
    card.innerHTML = `<div class="result-top"><strong>Hasil pemeriksaan</strong><span class="status-badge ${phishing ? "phishing" : "legitimate"}">${phishing ? "⚠ PHISHING" : "✓ LEGITIMATE"}</span></div><p class="result-url">${LinkAman.escapeHTML(data.url)}</p><div class="result-prob"><span>Probabilitas phishing</span><strong>${(probability * 100).toFixed(2)}%</strong></div><div class="prob-track"><span style="width:${Math.max(0, Math.min(100, probability * 100))}%"></span></div><p class="result-note">${phishing ? "Model mendeteksi karakteristik URL yang terindikasi phishing. Hindari membuka tautan ini." : "Model tidak mendeteksi karakteristik phishing berdasarkan fitur URL yang digunakan. Ini bukan jaminan keamanan mutlak."}<br>Waktu: ${LinkAman.escapeHTML(LinkAman.formatDate(data.scanned_at))}. Probabilitas merupakan estimasi model.</p>`;
    card.scrollIntoView({
      behavior: matchMedia("(prefers-reduced-motion: reduce)").matches
        ? "auto"
        : "smooth",
      block: "nearest",
    });
  }
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const url = input.value.trim();
    $("urlError").textContent = "";
    $("scanResult").hidden = true;
    if (!url) {
      $("urlError").textContent = "Masukkan URL yang ingin diperiksa.";
      input.focus();
      return;
    }
    if (url.length > 2048) {
      $("urlError").textContent =
        "URL terlalu panjang. Maksimal 2048 karakter.";
      return;
    }
    button.disabled = true;
    button.classList.add("is-loading");
    $("scanProgress").hidden = false;
    try {
      const result = await LinkAman.request("/api/predict", {
        method: "POST",
        body: JSON.stringify({ url }),
      });
      showResult(result.data);
      await loadDashboard();
    } catch (error) {
      $("urlError").textContent = error.message;
    } finally {
      button.disabled = false;
      button.classList.remove("is-loading");
      $("scanProgress").hidden = true;
    }
  });
  async function loadDashboard() {
    try {
      const stats = await LinkAman.request("/api/stats"),
        d = stats.data;
      $("totalScans").textContent = d.total_scans.toLocaleString("id-ID");
      $("phishingCount").textContent = d.phishing_count.toLocaleString("id-ID");
      $("legitimateCount").textContent =
        d.legitimate_count.toLocaleString("id-ID");
      $("phishingPercent").textContent = `${d.phishing_percentage.toFixed(1)}%`;
      $("phishingMeter").style.width =
        `${Math.min(100, d.phishing_percentage)}%`;
      const recent = $("recentScans");
      if (!d.recent_scans.length)
        recent.innerHTML =
          '<div class="recent-empty">Belum ada pemeriksaan URL. Mulai dengan memasukkan URL di atas.</div>';
      else
        recent.innerHTML = d.recent_scans
          .map(
            (r) =>
              `<div class="recent-item"><div style="min-width:0"><div class="recent-url" title="${LinkAman.escapeHTML(r.url)}">${LinkAman.escapeHTML(r.url)}</div><div class="recent-meta">${LinkAman.escapeHTML(LinkAman.formatDate(r.scanned_at))}</div></div><span class="status-badge ${r.label === 1 ? "phishing" : "legitimate"}">${r.label === 1 ? "PHISHING" : "LEGITIMATE"}</span></div>`,
          )
          .join("");
    } catch {
      $("recentScans").innerHTML =
        '<div class="recent-empty">Statistik belum dapat dimuat.</div>';
    }
  }
  loadDashboard();
})();
