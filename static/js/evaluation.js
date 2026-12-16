(() => {
  const root = document.getElementById("evaluationRoot");
  if (!root) return;
  const pct = (v) => (v == null ? "—" : `${(Number(v) * 100).toFixed(2)}%`);
  async function render() {
    try {
      const { data: d } = await LinkAman.request("/api/evaluation");
      const m = d.random_split.metrics,
        dm = d.domain_split.metrics;
      const cards = [
        ["Accuracy", m.accuracy],
        ["Precision · phishing", m.precision],
        ["Recall · phishing", m.recall],
        ["F1-Score · phishing", m.f1_score],
        ["ROC-AUC", m.roc_auc],
        ["Best model", null],
      ];
      root.innerHTML = `<div class="evaluation-grid">${cards.map(([n, v]) => `<article class="metric-card"><span>${n}</span><strong>${n === "Best model" ? LinkAman.escapeHTML(d.best_model || "—") : pct(v)}</strong><span>${n === "Best model" ? "Model terpilih berdasarkan aturan seleksi penelitian" : "Random Split"}</span></article>`).join("")}</div>
 <div class="evaluation-layout"><article class="card"><span class="eyebrow">RANDOM SPLIT</span><h2>Performa Random Forest</h2><p class="muted-copy">Metrik pengujian yang tersedia pada model_card.json.</p><table class="metric-table"><thead><tr><th>Metric</th><th>Random Split</th><th>Domain Split</th></tr></thead><tbody>${[
   ["Accuracy", "accuracy"],
   ["Precision (phishing)", "precision"],
   ["Recall (phishing)", "recall"],
   ["F1-Score (phishing)", "f1_score"],
   ["ROC-AUC", "roc_auc"],
 ]
   .map(
     ([n, k]) =>
       `<tr><td>${n}</td><td>${pct(m[k])}</td><td>${pct(dm[k])}</td></tr>`,
   )
   .join(
     "",
   )}</tbody></table><p class="muted-copy">Aturan pemilihan: ${LinkAman.escapeHTML(d.selection_rule || "Tidak tersedia.")}</p></article>
 <article class="card"><span class="eyebrow">DOMAIN SPLIT</span><h2>Confusion matrix</h2><p class="muted-copy">Nilai confusion matrix hanya ditampilkan jika tercatat pada model card.</p>${
   d.domain_split.confusion_matrix
     ? `<div class="confusion-grid">${[
         ["TN", d.domain_split.confusion_matrix.TN],
         ["FP", d.domain_split.confusion_matrix.FP],
         ["FN", d.domain_split.confusion_matrix.FN],
         ["TP", d.domain_split.confusion_matrix.TP],
       ]
         .map(
           ([k, v]) =>
             `<div class="confusion-cell"><strong>${v.toLocaleString("id-ID")}</strong><small>${k}</small></div>`,
         )
         .join("")}</div>`
     : '<p class="muted-copy">Confusion matrix tidak tersedia.</p>'
 }</article></div>
 <article class="card" style="margin-top:18px"><span class="eyebrow">ALGORITHM COMPARISON</span><h2>Ketersediaan hasil evaluasi</h2><table class="metric-table"><thead><tr><th>Algoritma</th><th>Status data evaluasi</th><th>Hasil</th></tr></thead><tbody><tr><td>Logistic Regression</td><td>Belum tersedia</td><td>—</td></tr><tr><td><strong>Random Forest</strong></td><td>Tersedia di model_card.json</td><td><span class="status-badge legitimate">BEST MODEL</span></td></tr><tr><td>Support Vector Machine</td><td>Belum tersedia</td><td>—</td></tr></tbody></table><p class="muted-copy">Metrik Logistic Regression dan SVM tidak dicantumkan karena file hasil evaluasinya tidak tersedia. Nilai tidak dibuat atau diperkirakan. Sumber: ${LinkAman.escapeHTML(d.source)}.</p></article>`;
    } catch (e) {
      root.innerHTML = `<article class="card empty-state"><h3>Data evaluasi tidak dapat dimuat</h3><p>${LinkAman.escapeHTML(e.message)}</p></article>`;
    }
  }
  render();
})();
