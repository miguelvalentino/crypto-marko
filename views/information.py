"""Halaman Information: Panduan Fitur Dashboard, Informasi Dataset, dan Spesifikasi Model."""

from pathlib import Path
import streamlit as st

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"


def render_feature_image(filename: str, caption: str):
    """Tampilkan foto jika file ada di folder assets, atau placeholder jika belum ada."""
    img_path = ASSETS_DIR / filename
    if img_path.exists():
        st.image(str(img_path), caption=caption, width="stretch")
    else:
        st.info(
            f"📸 **Template Foto:** Masukkan tangkapan layar ke `assets/{filename}` "
            f"untuk menampilkan gambar di sini.",
            icon=":material/add_photo_alternate:",
        )


st.title("Pusat Informasi Penelitian")
st.caption(
    "Panduan komprehensif mengenai fitur-fitur pada dashboard Marko, "
    "karakteristik dataset yang digunakan, dan spesifikasi arsitektur model prediksi."
)

tab_fitur, tab_dataset, tab_model = st.tabs([
    "Fitur Dashboard",
    "Informasi Dataset",
    "Spesifikasi Model",
])

with tab_fitur:
    st.subheader("Panduan & Fungsi Fitur Dashboard")
    st.markdown(
        "Dashboard **Marko** dirancang untuk membantu investor dan peneliti dalam "
        "menganalisis tren harga cryptocurrency serta merumuskan strategi alokasi portofolio optimal."
    )

    with st.expander("1. Pemilih Model & Cryptocurrency", expanded=True):
        st.markdown(
            """
            * **Pilihan Model (`LSTM` / `TCN`):** Mengganti arsitektur deep learning yang digunakan untuk memproyeksikan harga masa depan dan menghitung analisis portofolio.
            * **Pilihan Cryptocurrency (`BTC` / `ETH` / `SOL`):** Menentukan aset kripto yang ingin diamati tren grafik historis dan metrik performanya secara detail.
            """
        )
        render_feature_image(
            "fitur1_pemilih_model.png",
            "Tangkapan Layar: Kontrol Pemilihan Model Deep Learning & Cryptocurrency",
        )

    with st.expander("2. Grafik Prediksi Interaktif", expanded=True):
        st.markdown(
            """
            * **Garis Aktual (*Actual - 60 hari*):** Menampilkan pergerakan harga penutupan (*Close Price*) riil selama 60 hari terakhir dari bursa Indodax (IDR).
            * **Garis Proyeksi (*Predicted*):** Garis putus-putus titik proyeksi masa depan pada beberapa horizon waktu ($H+1, H+3, H+7, H+14,$ dan $H+30$).
            * **Ringkasan Nilai:** Menyajikan harga penutupan terakhir beserta rincian estimasi harga untuk masing-masing horizon secara cepat.
            """
        )
        render_feature_image(
            "fitur2_grafik_prediksi.png",
            "Tangkapan Layar: Grafik Tren Harga Aktual (60 hari) dan Proyeksi Multi-Horizon",
        )

    with st.expander("3. Pemilihan Horizon Prediksi & Evaluasi Model", expanded=True):
        st.markdown(
            """
            * **Tombol Horizon (1, 3, 7, 14, 30 hari):** Menentukan rentang target perkiraan waktu yang digunakan untuk bagian evaluasi akurasi, perhitungan expected return, dan optimasi portofolio.
            * **Metrik Evaluasi Backtesting:**
                * **MAE (*Mean Absolute Error*):** Rata-rata selisih absolut antara harga aktual dan harga prediksi dalam satuan Rupiah (semakin kecil semakin akurat).
                * **RMSE (*Root Mean Squared Error*):** Mengukur deviasi prediksi dengan memberikan penalti lebih besar pada selisih ekstrim (satuan Rupiah).
                * **MAPE (*Mean Absolute Percentage Error*):** Rata-rata persentase kesalahan relatif. Metrik ini dapat dibandingkan langsung antar aset karena independen terhadap skala nominal harga.
                * **$R^2$ (*R-Squared Score*):** Menunjukkan seberapa baik variasi pergerakan harga mampu dijelaskan oleh model. Nilai mendekati 1 menandakan prediksi sangat mendekati tren sebenarnya.
            """
        )
        render_feature_image(
            "fitur3_evaluasi_model.png",
            "Tangkapan Layar: Pilihan Horizon Waktu dan Metrik Akurasi Model",
        )

    with st.expander("4. Analisis per Aset (Expected Return & Risiko)", expanded=True):
        st.markdown(
            r"""
            * **Expected Return ($\mu$):** Estimasi persentase imbal hasil aset berdasarkan proyeksi harga model relatif terhadap harga penutupan terakhir:
              $$\mu = \frac{\text{Harga Prediksi} - \text{Harga Terakhir}}{\text{Harga Terakhir}} \times 100\%$$
            * **Risiko ($\sigma$):** Volatilitas pergerakan aset yang dihitung dari deviasi standar matriks kovariansi data historis 90 hari disesuaikan dengan panjang horizon.
            """
        )
        render_feature_image(
            "fitur4_analisis_aset.png",
            "Tangkapan Layar: Tabel Expected Return & Risiko Volatilitas per Koin",
        )

    with st.expander("5. Rekomendasi Bobot Portofolio Markowitz", expanded=True):
        st.markdown(
            r"""
            * **Slider Batas Minimum Bobot:** Pengguna dapat membatasi alokasi minimum (default 20%) untuk memastikan tidak ada aset yang memiliki alokasi 0% (*diversifikasi terjamin*).
            * **Optimasi Rasio Sharpe:** Sistem mencari komposisi bobot $(W_{\text{BTC}}, W_{\text{ETH}}, W_{\text{SOL}})$ yang memaksimalkan *Sharpe Ratio* terhadap suku bunga bebas risiko (*Risk-Free Rate* berbasis BI Rate tahunan ~5.75%).
            * **Indikator Portofolio:** Menampilkan perkiraan total expected return portofolio, total risiko, dan nilai *Sharpe Ratio*.
            """
        )
        render_feature_image(
            "fitur5_bobot_markowitz.png",
            "Tangkapan Layar: Rekomendasi Alokasi Bobot Portofolio Markowitz",
        )

    with st.expander("6. Simulasi Modal Investasi", expanded=True):
        st.markdown(
            """
            * **Input Modal Awal (Rp):** Masukkan besaran modal yang ingin disimulasikan.
            * **Kalkulasi Alokasi:** Sistem secara otomatis membagi dana ke masing-masing koin berdasarkan bobot Markowitz, menghitung unit koin yang didapat, memproyeksikan nilai akhir portofolio, dan menampilkan estimasi laba/rugi (*PnL* nominal dan persentase).
            """
        )
        render_feature_image(
            "fitur6_simulasi_modal.png",
            "Tangkapan Layar: Formulir Input Modal dan Hasil Simulasi Investasi",
        )

with tab_dataset:
    st.subheader("Karakteristik & Struktur Dataset")
    st.markdown(
        "Dataset yang digunakan dalam penelitian ini merupakan data deret waktu (*time-series*) "
        "harian cryptocurrency gabungan (*merged*) dari dua bursa dengan cakupan **1.500 hari** "
        "per aset (**4 Oktober 2022 s/d 11 November 2026**)."
    )

    col_data1, col_data2 = st.columns(2)
    with col_data1:
        st.markdown(
            """
            #### Aset Cryptocurrency
            1. **Bitcoin (BTC):** Aset kripto utama dengan kapitalisasi pasar terbesar di dunia.
            2. **Ethereum (ETH):** Platform smart contract dan aset kripto terbesar kedua.
            3. **Solana (SOL):** Blockchain generasi baru berkecepatan tinggi dengan volatilitas tinggi.
            """
        )
    with col_data2:
        st.markdown(
            """
            #### Sumber Dataset
            * **Indodax (Pasar Domestik IDR):** Data OHLCV `BTC/IDR`, `ETH/IDR`, `SOL/IDR` (target utama pada `Close_indodax`) serta pasangan kurs harian `USDT/IDR`.
            * **Binance (Pasar Global → IDR):** Data OHLCV `BTC/USDT`, `ETH/USDT`, `SOL/USDT` yang dikonversi ke IDR menggunakan kurs penutupan `USDT/IDR` Indodax untuk menangkap sentimen dan likuiditas global dalam skala seragam.
            * **Bank Indonesia (BI Rate):** Suku bunga acuan tahunan **5.75%** ($R_{f,\\text{daily}} = 0.0575 / 365$, diskalakan ke horizon $h$) untuk perhitungan *Sharpe Ratio*.
            """
        )

    st.markdown("---")
    st.markdown("#### Pembagian Dataset (*Chronological Split*)")
    st.markdown(
        "Dari **1.500 baris** data gabungan per aset, sebanyak 30 baris terakhir tanpa target "
        "horizon $H+30$ dibuang sehingga tersisa **1.470 baris** yang dibagi secara berurutan waktu (**70% / 15% / 15%**):"
    )

    df_split = [
        {
            "Subset": "Training (Latih)",
            "Proporsi": "70%",
            "Jumlah Baris": "1.029 baris",
            "Rentang Tanggal": "2022-10-04 s/d 2025-07-28",
            "Sekuens (Window 60)": "970 sekuens",
        },
        {
            "Subset": "Validation (Validasi)",
            "Proporsi": "15%",
            "Jumlah Baris": "220 baris",
            "Rentang Tanggal": "2025-07-29 s/d 2026-03-05",
            "Sekuens (Window 60)": "161 sekuens",
        },
        {
            "Subset": "Testing (Uji / Backtest)",
            "Proporsi": "15%",
            "Jumlah Baris": "221 baris",
            "Rentang Tanggal": "2026-03-06 s/d 2026-10-12",
            "Sekuens (Window 60)": "162 titik evaluasi",
        },
    ]
    st.dataframe(df_split, width="stretch", hide_index=True)

    st.markdown("---")
    st.markdown("#### Fitur Input (10 Fitur OHLCV)")
    st.markdown(
        "Setiap sampel input model dibentuk dari data transaksi harian (OHLCV) kedua bursa yang seluruhnya berskala Rupiah (IDR):"
    )

    df_fitur = [
        {"No": 1, "Nama Fitur": "Open_indodax", "Bursa": "Indodax (IDR)", "Deskripsi": "Harga pembukaan harian di Indodax"},
        {"No": 2, "Nama Fitur": "High_indodax", "Bursa": "Indodax (IDR)", "Deskripsi": "Harga tertinggi harian di Indodax"},
        {"No": 3, "Nama Fitur": "Low_indodax", "Bursa": "Indodax (IDR)", "Deskripsi": "Harga terendah harian di Indodax"},
        {"No": 4, "Nama Fitur": "Close_indodax", "Bursa": "Indodax (IDR)", "Deskripsi": "Harga penutupan harian di Indodax (Target Utama)"},
        {"No": 5, "Nama Fitur": "Volume_indodax", "Bursa": "Indodax (IDR)", "Deskripsi": "Volume perdagangan harian aset di Indodax"},
        {"No": 6, "Nama Fitur": "Open_binance", "Bursa": "Binance (USDT → IDR)", "Deskripsi": "Harga pembukaan harian Binance dikonversi ke IDR"},
        {"No": 7, "Nama Fitur": "High_binance", "Bursa": "Binance (USDT → IDR)", "Deskripsi": "Harga tertinggi harian Binance dikonversi ke IDR"},
        {"No": 8, "Nama Fitur": "Low_binance", "Bursa": "Binance (USDT → IDR)", "Deskripsi": "Harga terendah harian Binance dikonversi ke IDR"},
        {"No": 9, "Nama Fitur": "Close_binance", "Bursa": "Binance (USDT → IDR)", "Deskripsi": "Harga penutupan harian Binance dikonversi ke IDR"},
        {"No": 10, "Nama Fitur": "Volume_binance", "Bursa": "Binance (USDT → IDR)", "Deskripsi": "Volume perdagangan harian Binance dalam nilai IDR"},
    ]
    st.dataframe(df_fitur, width="stretch", hide_index=True)

    st.markdown("---")
    st.markdown("#### Pengolahan Data (*Preprocessing*)")
    st.markdown(
        r"""
        * **Window Size (Lookback Period):** **60 hari**. Model menerima input urutan data 60 hari ke belakang ($60 \times 10$ fitur) untuk memprediksi harga masa depan.
        * **Normalisasi Fitur & Target:** Menggunakan `MinMaxScaler(feature_range=(0, 1))`. Scaler fitur di-*fit* hanya pada data latih (*training set*) untuk mencegah kebocoran data (*data leakage*), sedangkan `target_scaler` di-*fit* terpisah per model, aset, dan horizon.
        * **Inverse Transform:** Nilai prediksi output dikembalikan ke nominal harga asli Rupiah menggunakan `target_scaler` masing-masing horizon.
        * **Multi-Horizon Forecasting:** Sebanyak **30 model** dilatih terpisah (2 arsitektur $\times$ 3 aset $\times$ 5 horizon waktu: $H+1, H+3, H+7, H+14,$ dan $H+30$).
        """
    )

with tab_model:
    st.subheader("Spesifikasi Teknis & Arsitektur Model")
    st.markdown(
        "Penelitian ini mengimplementasikan dua arsitektur *Deep Learning* hasil *hyperparameter tuning* terbaru "
        "untuk peramalan harga deret waktu. Berikut adalah rincian lapisan arsitektur, parameter, dan konfigurasi pelatihan yang digunakan:"
    )

    col_lstm, col_tcn = st.columns(2)

    with col_lstm:
        st.markdown(
            """
            ### 1. Arsitektur LSTM (Long Short-Term Memory)
            Model berbasis *stacked recurrent neural network* dua lapis untuk menangkap ketergantungan temporal jangka pendek maupun panjang.

            * **Dimensi Input:** `(Batch, 60, 10)` — *60 time steps × 10 fitur OHLCV*
            * **Lapisan 1 (LSTM Layer 1):** **64 unit** dengan `return_sequences=True`, meneruskan seluruh representasi sekuens ke lapisan berikutnya.
            * **Lapisan 2 (Dropout Layer 1):** **Tingkat 0.2 (20%)**, regularisasi setelah lapisan LSTM pertama.
            * **Lapisan 3 (LSTM Layer 2):** **32 unit** dengan `return_sequences=False`, merangkum status temporal akhir sekuens.
            * **Lapisan 4 (Dropout Layer 2):** **Tingkat 0.4 (40%)**, regularisasi lebih kuat untuk mencegah *overfitting* sebelum *dense head*.
            * **Lapisan 5 (Dense Layer):** **16 unit**, fungsi aktivasi **ReLU** untuk ekstraksi fitur non-linear.
            * **Lapisan 6 (Output Layer):** **1 unit (`Dense` Linear)**, menghasilkan nilai estimasi harga skalar.
            """
        )

    with col_tcn:
        st.markdown(
            r"""
            ### 2. Arsitektur TCN (Temporal Convolutional Network)
            Model berbasis konvolusi temporal 1D dengan sambungan residual dan filter kausal terdilatasi (*receptive field* 61 langkah waktu, mencakup seluruh *window* 60 hari).

            * **Dimensi Input:** `(Batch, 60, 10)` — *60 time steps × 10 fitur OHLCV*
            * **Blok Residual (4 Tingkat Dilasi):**
                * Menggunakan dilation rate: $d \in \{1, 2, 4, 8\}$
                * Tiap blok berisi: `Conv1D(64 filters, kernel_size=3, padding="causal", activation="relu")` $\rightarrow$ `Dropout(0.2)` $\rightarrow$ `Conv1D(64 filters, kernel_size=3, padding="causal", activation="relu")`
                * Dilengkapi *residual shortcut* (`Add` + aktivasi `ReLU`) dengan proyeksi `Conv1D(64, kernel_size=1, padding="same")` bila jumlah kanal input berbeda.
            * **Ekstraksi Sekuens Akhir:** `Lambda(lambda t: t[:, -1, :])` (mengambil representasi pada *last timestep* keluaran blok residual).
            * **Lapisan Dense:** **32 unit**, fungsi aktivasi **ReLU**.
            * **Lapisan Output:** **1 unit (`Dense` Linear)** untuk nilai estimasi harga skalar.
            """
        )

    st.markdown("---")
    st.markdown("#### Konfigurasi Hyperparameter Pelatihan (*Training Setup*)")
    st.markdown(
        "Kedua model dilatih dengan protokol hyperparameter hasil tuning yang setara (*fair comparison*):"
    )

    df_hyperparams = [
        {"Komponen / Hyperparameter": "Window Size (Lookback)", "Nilai / Pengaturan": "60 hari (60 time steps)"},
        {"Komponen / Hyperparameter": "Jumlah Fitur Input", "Nilai / Pengaturan": "10 fitur (OHLCV Indodax IDR & Binance terkonversi IDR)"},
        {"Komponen / Hyperparameter": "Fungsi Optimasi (Optimizer)", "Nilai / Pengaturan": "Adam (Adaptive Moment Estimation)"},
        {"Komponen / Hyperparameter": "Learning Rate Awal", "Nilai / Pengaturan": "0.001 (1e-3)"},
        {"Komponen / Hyperparameter": "Learning Rate Scheduler", "Nilai / Pengaturan": "ReduceLROnPlateau (monitor='val_loss', factor=0.5, patience=5, min_lr=1e-5)"},
        {"Komponen / Hyperparameter": "Fungsi Kerugian (Loss Function)", "Nilai / Pengaturan": "MAE (Mean Absolute Error)"},
        {"Komponen / Hyperparameter": "Jumlah Epoch Maksimum", "Nilai / Pengaturan": "100 Epochs"},
        {"Komponen / Hyperparameter": "Ukuran Batch (Batch Size)", "Nilai / Pengaturan": "16"},
        {"Komponen / Hyperparameter": "Mekanisme Penghentian Dini (Early Stopping)", "Nilai / Pengaturan": "Monitor 'val_loss', Patience = 15, Restore Best Weights"},
        {"Komponen / Hyperparameter": "Pembagian Data (Train / Val / Test)", "Nilai / Pengaturan": "70% Latih (1.029 baris) / 15% Validasi (220 baris) / 15% Uji (221 baris)"},
        {"Komponen / Hyperparameter": "Reproducibility (Multi-Seed)", "Nilai / Pengaturan": "3 seed deterministik per model/aset/horizon (42, 123, 2024); model kanonik rep=0 digunakan di dashboard"},
    ]
    st.dataframe(df_hyperparams, width="stretch", hide_index=True)

    st.markdown("---")
    st.markdown("#### Ringkasan Komparasi Teknis: LSTM vs TCN")

    df_komparasi = [
        {
            "Parameter Teknis": "Arsitektur Inti",
            "LSTM (Long Short-Term Memory)": "Stacked 2-Layer LSTM (64 → 32 Hidden Units)",
            "TCN (Temporal Convolutional Network)": "4 Residual Blocks × 2 Conv1D (64 Filters; Kernel: 3)",
        },
        {
            "Parameter Teknis": "Mekanisme Temporal",
            "LSTM (Long Short-Term Memory)": "Gated Recurrent (Forget, Input, Output)",
            "TCN (Temporal Convolutional Network)": "Dilated Causal Convolutions (Dilations: 1, 2, 4, 8)",
        },
        {
            "Parameter Teknis": "Regularisasi",
            "LSTM (Long Short-Term Memory)": "Dropout 20% setelah LSTM(64) & Dropout 40% setelah LSTM(32)",
            "TCN (Temporal Convolutional Network)": "Dropout 20% di dalam setiap Residual Block",
        },
        {
            "Parameter Teknis": "Ekstraksi & Dense Head",
            "LSTM (Long Short-Term Memory)": "return_sequences=False → Dense(16, ReLU) → Dense(1)",
            "TCN (Temporal Convolutional Network)": "Last Timestep (t[:, -1, :]) → Dense(32, ReLU) → Dense(1)",
        },
        {
            "Parameter Teknis": "Optimizer, LR & Loss",
            "LSTM (Long Short-Term Memory)": "Adam (lr=0.001 + ReduceLROnPlateau), Loss MAE, Batch 16",
            "TCN (Temporal Convolutional Network)": "Adam (lr=0.001 + ReduceLROnPlateau), Loss MAE, Batch 16",
        },
        {
            "Parameter Teknis": "Sifat Komputasi",
            "LSTM (Long Short-Term Memory)": "Sekuensial berurutan langkah per langkah",
            "TCN (Temporal Convolutional Network)": "Paralel menyeluruh di seluruh urutan input",
        },
        {
            "Parameter Teknis": "Pencegahan Kebocoran Waktu",
            "LSTM (Long Short-Term Memory)": "Alami dari arah rekursif waktu",
            "TCN (Temporal Convolutional Network)": "Dipaksa melalui Causal Padding (padding='causal')",
        },
    ]
    st.dataframe(df_komparasi, width="stretch", hide_index=True)
