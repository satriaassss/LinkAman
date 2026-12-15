# LinkAman --- Design System

**Versi:** 1.0\
**Status:** Fondasi desain untuk tahap implementasi\
**Primary visual reference:** Huddly SaaS dashboard yang diberikan
sebagai referensi proyek.

Dokumen ini merupakan sumber utama keputusan visual LinkAman. Setiap
halaman, komponen, dan state antarmuka wajib mengikuti token dan pedoman
di dalam dokumen ini. Perubahan sistem desain harus dicatat di sini
sebelum diterapkan ke kode.

------------------------------------------------------------------------

## 1. Design Philosophy

### Tujuan visual

LinkAman adalah aplikasi pemeriksaan karakteristik URL untuk membantu
pengguna memahami indikasi phishing. Antarmuka harus terasa seperti
produk SaaS keamanan digital yang profesional, tenang, mudah dipahami,
dan dapat dipercaya.

### Karakter desain

-   Premium modern SaaS, minimalis, terang, dan lapang.
-   Soft glassmorphism digunakan secara terbatas pada panel utama atau
    elemen floating.
-   Latar biru pastel dengan gradasi halus; konten utama berada pada
    panel putih.
-   Rounded interface, border tipis, dan shadow lembut.
-   Lime green digunakan sebagai aksen interaksi, bukan sebagai warna
    dominan seluruh halaman.
-   Status legitimate dan phishing dibedakan dengan warna status yang
    lembut serta label teks dan ikon; jangan mengandalkan warna saja.

### Referensi visual utama

Adaptasi komposisi Huddly: - Background atmosferik biru langit dan
landscape di bagian bawah. - Panel dashboard putih besar dengan sudut
membulat. - Navbar ringkas pada bagian atas panel. - Konten desktop dua
kolom dengan hierarki yang jelas. - Kartu informasi putih, highlight
lembut, dan tombol pill beraksen lime.

LinkAman mengadaptasi bahasa visual tersebut, bukan menyalin merek,
teks, atau konten Huddly.

### Prinsip UX

1.  **Clarity first:** input URL dan hasil klasifikasi menjadi fokus
    utama.
2.  **Explain the scope:** jelaskan bahwa sistem menganalisis teks dan
    struktur URL, bukan membuka website.
3.  **Honest security language:** legitimate berarti model tidak
    mengklasifikasikan URL sebagai phishing; bukan jaminan bahwa URL
    pasti aman.
4.  **Visible feedback:** loading, error, empty state, dan hasil harus
    mudah dikenali.
5.  **Consistency:** komponen yang sama memiliki tampilan dan perilaku
    yang sama di semua halaman.
6.  **Responsive by design:** layout disusun ulang sesuai lebar layar,
    bukan sekadar diperkecil.

------------------------------------------------------------------------

## 2. Color System

### Primary colors

  ---------------------------------------------------------------------------
  Token                       Value                   Penggunaan
  --------------------------- ----------------------- -----------------------
  `--color-primary`           `#D8FF35`               Tombol utama, selected
                                                      highlight, aksen

  `--color-primary-hover`     `#C6EE25`               Hover tombol utama

  `--color-primary-pressed`   `#B5DB1E`               Active/pressed state

  `--color-primary-ink`       `#20251A`               Teks di atas lime
  ---------------------------------------------------------------------------

### Background colors

  -----------------------------------------------------------------------------------
  Token                          Value                        Penggunaan
  ------------------------------ ---------------------------- -----------------------
  `--color-background`           `#DDEFFA`                    Dasar background
                                                              halaman

  `--color-background-soft`      `#F2F8FC`                    Area latar sekunder

  `--color-background-blue`      `#CBEAFF`                    Highlight biru lembut

  `--color-background-overlay`   `rgba(232, 244, 250, .72)`   Overlay/frosted surface
  -----------------------------------------------------------------------------------

### Surface colors

  Token                     Value       Penggunaan
  ------------------------- ----------- --------------------------------
  `--color-surface`         `#FFFFFF`   Panel dan card utama
  `--color-surface-soft`    `#F7F8F5`   Area isi card sekunder
  `--color-surface-muted`   `#F3F5F2`   Input dan tabel hover
  `--color-border`          `#E9ECEF`   Border default
  `--color-border-strong`   `#DDE3E7`   Border fokus nonaktif/struktur

### Text colors

  Token                      Value       Penggunaan
  -------------------------- ----------- -------------------------
  `--color-text`             `#17191B`   Heading dan teks utama
  `--color-text-secondary`   `#777D83`   Deskripsi dan metadata
  `--color-text-muted`       `#9AA1A7`   Placeholder dan caption
  `--color-text-inverse`     `#FFFFFF`   Teks pada tombol gelap

### Status colors

  Token                   Value       Penggunaan
  ----------------------- ----------- --------------------------
  `--color-success`       `#B9E8A0`   Latar status legitimate
  `--color-success-ink`   `#285B32`   Teks/ikon legitimate
  `--color-danger`        `#F3A7A7`   Latar status phishing
  `--color-danger-ink`    `#812D35`   Teks/ikon phishing
  `--color-warning`       `#F5E49B`   Peringatan dan perhatian
  `--color-warning-ink`   `#705A12`   Teks/ikon peringatan
  `--color-info`          `#CBEAFF`   Informasi netral
  `--color-info-ink`      `#285A78`   Teks/ikon informasi

Status legitimate tidak boleh diberi label "100% aman". Gunakan kalimat
seperti "Tidak terindikasi phishing oleh model". Untuk status phishing,
gunakan "Terindikasi phishing" dan sertakan probabilitas model sebagai
estimasi, bukan kepastian mutlak.

### Gradient definitions

-   `--gradient-page`: gradasi vertikal `#DDEFFA` ke `#F2F8FC`.
-   `--gradient-highlight`: gradasi lembut `#EAF7FF` ke `#CBEAFF`.
-   `--gradient-panel`: putih semi-transparan ke putih solid; hanya
    untuk permukaan floating.
-   Gradient tidak digunakan pada setiap card. Sebagian besar permukaan
    tetap putih atau `surface-soft`.

------------------------------------------------------------------------

## 3. Typography System

### Font utama

Gunakan **Manrope** sebagai font utama. Font ini memiliki karakter
geometris modern dan tetap mudah dibaca untuk dashboard. Sediakan
fallback `Inter`, `system-ui`, dan `sans-serif`.

### Font weights

-   400: body dan deskripsi.
-   500: label, navigasi, dan metadata penting.
-   600: tombol, subheading, dan card title.
-   700: page heading dan angka metrik penting.
-   Hindari penggunaan 800/900 secara berlebihan.

### Type scale

  Token                     Desktop   Mobile   Weight   Line height
  ----------------------- --------- -------- -------- -------------
  `--font-size-display`        36px     30px      700          1.15
  `--font-size-h1`             30px     26px      700           1.2
  `--font-size-h2`             22px     20px      700          1.25
  `--font-size-h3`             18px     17px      600          1.35
  `--font-size-body-lg`        16px     16px      400           1.6
  `--font-size-body`           14px     14px      400          1.55
  `--font-size-small`          12px     12px      500          1.45
  `--font-size-caption`        11px     11px      500           1.4

Gunakan ukuran heading secara konsisten. Jangan mengecilkan teks penting
hingga sulit dibaca hanya demi menampung lebih banyak informasi.

------------------------------------------------------------------------

## 4. Spacing System

Gunakan basis kelipatan 4px.

  Token            Value
  -------------- -------
  `--space-1`        4px
  `--space-2`        8px
  `--space-3`       12px
  `--space-4`       16px
  `--space-5`       20px
  `--space-6`       24px
  `--space-8`       32px
  `--space-10`      40px
  `--space-12`      48px
  `--space-16`      64px

### Penerapan

-   Padding halaman desktop: 32--40px.
-   Padding halaman tablet: 24px.
-   Padding halaman mobile: 16px.
-   Card standar: 20--24px.
-   Card padat seperti metric: 16--20px.
-   Grid gap desktop: 20--24px.
-   Grid gap tablet/mobile: 12--16px.
-   Jarak antar-section: 28--40px.
-   Jarak label ke input: 8px.

Jangan menggunakan margin acak jika token spacing yang tersedia sudah
mencukupi.

------------------------------------------------------------------------

## 5. Border Radius

  Token               Value Penggunaan
  ----------------- ------- ----------------------------
  `--radius-sm`         8px Badge kecil, elemen kompak
  `--radius-md`        12px Input, tombol sekunder
  `--radius-lg`        18px Card standar
  `--radius-xl`        24px Card utama dan section
  `--radius-2xl`       30px Panel dashboard utama
  `--radius-pill`     999px Badge pill dan tombol pill

Panel utama harus memiliki radius lebih besar dibanding card di
dalamnya. Jangan mencampur radius tanpa alasan.

------------------------------------------------------------------------

## 6. Shadow System

  -------------------------------------------------------------------------------------
  Token                   Value                                 Penggunaan
  ----------------------- ------------------------------------- -----------------------
  `--shadow-card`         `0 4px 18px rgba(28, 48, 62, .045)`   Card standar

  `--shadow-panel`        `0 22px 70px rgba(35, 64, 82, .13)`   Panel dashboard utama

  `--shadow-floating`     `0 12px 34px rgba(35, 64, 82, .10)`   Dropdown dan floating
                                                                control

  `--shadow-modal`        `0 24px 80px rgba(18, 30, 38, .20)`   Modal
  -------------------------------------------------------------------------------------

Shadow harus terasa ringan. Gunakan border tipis sebagai pembentuk batas
utama, bukan shadow gelap.

------------------------------------------------------------------------

## 7. Component Guidelines

### Navbar

-   Berada di bagian atas panel utama.
-   Logo LinkAman di kiri; navigasi di tengah/kanan untuk desktop.
-   Navigasi: Dashboard, Scan URL, Riwayat, Evaluasi Model, Tentang.
-   Halaman aktif menggunakan pill gelap atau highlight lembut.
-   Mobile menggunakan menu ringkas; jangan memaksakan seluruh menu
    dalam satu baris.

### Sidebar

Sidebar bukan pola utama. Gunakan hanya jika jumlah menu bertambah dan
benar-benar membutuhkan navigasi bertingkat. Untuk versi awal, navbar
horizontal lebih dekat dengan referensi Huddly dan lebih sederhana.

### Buttons

-   Primary: lime solid, teks gelap, radius pill.
-   Secondary: putih, border tipis, teks utama.
-   Tertiary: transparan, tanpa border, untuk aksi ringan.
-   Danger: gunakan status merah lembut hanya untuk aksi destruktif.
-   Tinggi tombol utama 44--48px.
-   Sediakan hover, active, disabled, dan loading state.
-   Label tombol harus berupa aksi jelas, misalnya "Scan URL".

### Input fields

-   Tinggi minimum 48px.
-   Background putih atau `surface-soft`.
-   Border tipis dan radius medium.
-   Label selalu terlihat; placeholder bukan pengganti label.
-   Focus ring terlihat jelas.
-   Input URL mendukung paste dan tombol clear jika diperlukan.

### URL scan form

-   Menjadi elemen paling menonjol pada dashboard.
-   Tampilkan label "Masukkan URL yang ingin diperiksa".
-   Berikan contoh format URL sebagai helper text.
-   Tombol scan memiliki loading state dan tidak dapat diklik berulang
    saat request berjalan.
-   Jelaskan bahwa LinkAman hanya menganalisis karakteristik URL dan
    tidak membuka alamat tersebut.
-   Validasi dan error ditampilkan dekat field.

### Result cards

-   Tampilkan URL yang diperiksa, label prediksi, probabilitas phishing,
    dan waktu pemeriksaan.
-   Gunakan `success` untuk legitimate dan `danger` untuk phishing.
-   Sertakan penjelasan bahwa probabilitas merupakan output model.
-   Jangan menyatakan hasil legitimate sebagai jaminan keamanan.
-   Jika input tidak valid atau prediksi gagal, tampilkan error state,
    bukan result card.

### Metric cards

-   Angka menjadi fokus visual.
-   Label metrik jelas dan satuan dicantumkan bila relevan.
-   Gunakan ikon sederhana dan badge kecil jika ada konteks tambahan.
-   Jangan menampilkan statistik yang belum benar-benar berasal dari
    database.

### Data tables

-   Header memiliki kontras cukup dan ukuran teks ringkas.
-   Baris memiliki padding vertikal 12--14px.
-   URL panjang boleh dipotong secara visual, tetapi harus dapat dibaca
    lengkap melalui detail/tooltip atau pembungkus yang sesuai.
-   Sediakan empty state, search, dan filter.
-   Mobile: ubah tabel menjadi daftar/card atau gunakan overflow yang
    terkontrol; hindari overflow halaman.

### Badges

-   Bentuk pill.
-   Gunakan warna status yang lembut.
-   Selalu sertakan teks status; warna saja tidak cukup.

### Alerts

-   Informasi: biru lembut.
-   Peringatan: kuning lembut.
-   Error: merah lembut.
-   Sukses: hijau lembut.
-   Alert berisi pesan singkat dan tindakan berikutnya jika diperlukan.

### Progress indicators

-   Loading scan menggunakan spinner atau progress indicator sederhana.
-   Jangan menampilkan persentase progres palsu jika proses tidak
    melaporkan progres.
-   Gunakan teks "Sedang menganalisis karakteristik URL..." untuk state
    proses.

### Modal

-   Digunakan untuk detail atau konfirmasi penting saja.
-   Memiliki overlay lembut, panel putih, radius besar, dan shadow
    modal.
-   Dapat ditutup dengan tombol close dan keyboard Escape.
-   Fokus keyboard harus tetap berada di dalam modal saat terbuka.

### Empty states

-   Gunakan ikon/ilustrasi sederhana, judul ringkas, dan satu instruksi.
-   Contoh history kosong: "Belum ada pemeriksaan URL" dan ajakan untuk
    melakukan scan.
-   Jangan mengisi tabel dengan data contoh seolah-olah berasal dari
    pengguna.

### Loading states

-   Gunakan skeleton untuk konten yang sedang dimuat jika sesuai.
-   Gunakan spinner pada aksi scan.
-   Hindari layout shift; pertahankan ruang komponen selama loading.

------------------------------------------------------------------------

## 8. Layout System

### Main container

-   Lebar maksimum konten dashboard: 1440px.
-   Lebar panel utama mengikuti viewport dengan margin luar yang cukup.
-   Panel utama menggunakan background putih, border semi-transparan,
    radius 30px, dan shadow panel.
-   Background halaman tetap konsisten di seluruh halaman.

### Desktop --- ≥ 1200px

-   Navbar horizontal.
-   Dashboard dua kolom: kolom utama sekitar 1.7fr dan kolom pendukung
    sekitar 1fr.
-   Area scanner dan hasil terbaru berada di kolom utama.
-   Ringkasan, informasi keamanan, atau aktivitas terbaru berada di
    kolom pendukung.
-   Metric cards dapat disusun dalam grid 3 kolom bila ruang cukup.

### Tablet --- 768px sampai 1199px

-   Kurangi padding panel.
-   Dashboard dapat memakai dua kolom dengan proporsi lebih seimbang
    jika konten cukup.
-   Jika ruang tidak memadai, pindahkan kolom pendukung ke bawah.
-   Metric cards dapat menjadi 2 kolom.

### Mobile --- di bawah 768px

-   Satu kolom.
-   Navbar menjadi compact menu.
-   Panel utama memenuhi lebar layar dengan margin 8--12px.
-   Radius panel dapat diturunkan.
-   Metric cards menjadi satu atau dua kolom sesuai lebar.
-   Form scan dan tombol utama memenuhi lebar.
-   Tabel berubah menjadi card list atau overflow terkontrol.
-   Tidak boleh ada horizontal page overflow.

### Grid

Gunakan CSS Grid/Flexbox dengan breakpoint yang konsisten. Hindari fixed
width pada komponen utama. Lebar elemen harus fleksibel dan teks panjang
harus dapat membungkus.

------------------------------------------------------------------------

## 9. Motion and Interaction

-   Durasi transisi standar: 160--220ms.
-   Easing: `cubic-bezier(.2, .7, .2, 1)`.
-   Hover card: perubahan shadow/border sangat halus; hindari gerakan
    besar.
-   Hover button: perubahan warna dan sedikit perubahan shadow.
-   Focus: outline/ring yang terlihat dan tidak hanya mengandalkan
    perubahan warna.
-   Loading: spinner berputar halus; tombol scan dinonaktifkan selama
    request.
-   Result reveal: opacity dan translate kecil, tanpa animasi
    berlebihan.
-   Hormati `prefers-reduced-motion: reduce`.
-   Semua aksi harus tetap dapat digunakan tanpa animasi.

------------------------------------------------------------------------

## 10. Accessibility

-   Pertahankan kontras teks yang memadai, terutama teks kecil di atas
    pastel.
-   Status phishing/legitimate harus memiliki label teks, bukan warna
    saja.
-   Semua input memiliki label yang terhubung secara semantik.
-   Tombol memiliki nama aksi yang jelas.
-   Navigasi dapat dioperasikan dengan keyboard.
-   Focus state harus terlihat.
-   Urutan heading harus logis.
-   Gunakan elemen HTML semantik.
-   Error input dikaitkan dengan field terkait dan dijelaskan dalam
    teks.
-   Jangan gunakan lime sebagai warna teks kecil di atas putih.
-   Pastikan layout tetap terbaca pada zoom browser 200%.
-   Hormati preferensi reduced motion.

------------------------------------------------------------------------

## 11. Design Do and Don'ts

### Do

-   Gunakan panel putih besar sebagai pusat dashboard.
-   Pertahankan background biru pastel yang lembut.
-   Gunakan lime untuk aksi utama dan highlight terpilih.
-   Gunakan whitespace untuk memisahkan kelompok informasi.
-   Gunakan Manrope secara konsisten.
-   Gunakan warna status lembut dengan label tekstual.
-   Tampilkan sumber dan konteks angka evaluasi model.
-   Tampilkan batasan analisis URL secara transparan.
-   Gunakan komponen yang sama untuk pola interaksi yang sama.

### Don't

-   Jangan mengubah dashboard menjadi template admin Bootstrap generik.
-   Jangan menggunakan dark dashboard sebagai tema utama.
-   Jangan memberi gradient pada semua card.
-   Jangan memakai shadow hitam yang tebal.
-   Jangan menggunakan terlalu banyak warna aksen.
-   Jangan menampilkan data dummy seolah-olah data nyata.
-   Jangan menyatakan URL legitimate pasti aman.
-   Jangan menambahkan klaim bahwa sistem memeriksa konten website,
    HTML, atau reputasi domain.
-   Jangan membuka URL yang sedang diperiksa.
-   Jangan membuat token visual baru tanpa memperbarui dokumen ini.

------------------------------------------------------------------------

## 12. CSS Design Tokens

Token berikut menjadi dasar implementasi CSS. Jika nilai token berubah,
perbarui bagian terkait di dokumen ini.

``` css
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700&display=swap');

:root {
  /* Typography */
  --font-family-base: 'Manrope', 'Inter', system-ui, sans-serif;
  --font-weight-regular: 400;
  --font-weight-medium: 500;
  --font-weight-semibold: 600;
  --font-weight-bold: 700;

  --font-size-display: 36px;
  --font-size-h1: 30px;
  --font-size-h2: 22px;
  --font-size-h3: 18px;
  --font-size-body-lg: 16px;
  --font-size-body: 14px;
  --font-size-small: 12px;
  --font-size-caption: 11px;

  /* Primary */
  --color-primary: #D8FF35;
  --color-primary-hover: #C6EE25;
  --color-primary-pressed: #B5DB1E;
  --color-primary-ink: #20251A;

  /* Background */
  --color-background: #DDEFFA;
  --color-background-soft: #F2F8FC;
  --color-background-blue: #CBEAFF;
  --color-background-overlay: rgba(232, 244, 250, .72);

  /* Surface and border */
  --color-surface: #FFFFFF;
  --color-surface-soft: #F7F8F5;
  --color-surface-muted: #F3F5F2;
  --color-border: #E9ECEF;
  --color-border-strong: #DDE3E7;

  /* Text */
  --color-text: #17191B;
  --color-text-secondary: #777D83;
  --color-text-muted: #9AA1A7;
  --color-text-inverse: #FFFFFF;

  /* Status */
  --color-success: #B9E8A0;
  --color-success-ink: #285B32;
  --color-danger: #F3A7A7;
  --color-danger-ink: #812D35;
  --color-warning: #F5E49B;
  --color-warning-ink: #705A12;
  --color-info: #CBEAFF;
  --color-info-ink: #285A78;

  /* Gradients */
  --gradient-page: linear-gradient(180deg, #DDEFFA 0%, #F2F8FC 100%);
  --gradient-highlight: linear-gradient(135deg, #EAF7FF 0%, #CBEAFF 100%);
  --gradient-panel: linear-gradient(145deg, rgba(255,255,255,.96), #FFFFFF);

  /* Spacing */
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 20px;
  --space-6: 24px;
  --space-8: 32px;
  --space-10: 40px;
  --space-12: 48px;
  --space-16: 64px;

  /* Radius */
  --radius-sm: 8px;
  --radius-md: 12px;
  --radius-lg: 18px;
  --radius-xl: 24px;
  --radius-2xl: 30px;
  --radius-pill: 999px;

  /* Shadows */
  --shadow-card: 0 4px 18px rgba(28, 48, 62, .045);
  --shadow-panel: 0 22px 70px rgba(35, 64, 82, .13);
  --shadow-floating: 0 12px 34px rgba(35, 64, 82, .10);
  --shadow-modal: 0 24px 80px rgba(18, 30, 38, .20);

  /* Motion */
  --motion-fast: 160ms;
  --motion-normal: 200ms;
  --motion-ease: cubic-bezier(.2, .7, .2, 1);

  /* Layout */
  --container-max: 1440px;
  --page-padding-desktop: 36px;
  --page-padding-tablet: 24px;
  --page-padding-mobile: 16px;
  --grid-gap: 20px;

  /* Focus */
  --focus-ring: 0 0 0 3px rgba(91, 151, 190, .28);
}

/* Global baseline */
* {
  box-sizing: border-box;
}

html {
  color-scheme: light;
  scroll-behavior: smooth;
}

body {
  margin: 0;
  min-width: 320px;
  color: var(--color-text);
  background: var(--gradient-page);
  font-family: var(--font-family-base);
  font-size: var(--font-size-body);
  line-height: 1.55;
}

button,
input,
textarea,
select {
  font: inherit;
}

button {
  cursor: pointer;
}

button:focus-visible,
a:focus-visible,
input:focus-visible,
textarea:focus-visible,
select:focus-visible {
  outline: none;
  box-shadow: var(--focus-ring);
}

@media (max-width: 1199px) {
  :root {
    --font-size-display: 32px;
    --font-size-h1: 28px;
    --page-padding-desktop: var(--page-padding-tablet);
    --grid-gap: 16px;
  }
}

@media (max-width: 767px) {
  :root {
    --font-size-display: 30px;
    --font-size-h1: 26px;
    --font-size-h2: 20px;
    --font-size-h3: 17px;
    --page-padding-desktop: var(--page-padding-mobile);
    --grid-gap: 12px;
  }

  html {
    scroll-behavior: auto;
  }
}

@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    scroll-behavior: auto !important;
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

------------------------------------------------------------------------

## Design governance

1.  `design.md` adalah sumber kebenaran untuk keputusan visual.
2.  Implementasi CSS mengambil nilai dari token di bagian 12.
3.  Komponen baru harus mengikuti pedoman komponen di bagian 7.
4.  Perubahan token harus diperbarui di dokumen dan CSS pada tahap yang
    sama.
5.  Pengecualian hanya boleh dibuat jika ada kebutuhan UX atau
    aksesibilitas yang jelas dan didokumentasikan.
6.  Sebelum halaman dinyatakan selesai, periksa konsistensi desktop,
    tablet, mobile, focus, hover, loading, error, dan empty state.
