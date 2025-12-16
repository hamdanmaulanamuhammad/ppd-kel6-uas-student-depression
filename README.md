# Student Depression Prediction API

API berbasis Flask untuk memprediksi risiko depresi mahasiswa menggunakan model AdaBoost yang sudah dilatih dan disimpan di folder `script_deployment/model`.

## Ringkasan Repositori

| Folder / File | Deskripsi |
| --- | --- |
| `app/` | Aset front-end statis (HTML/JS) jika ingin membuat UI sederhana. |
| `script_deployment/` | Seluruh kode backend, Dockerfile, serta contoh konfigurasi deployment. |
| `PPD Kelompok 6.ipynb` | Notebook eksplorasi dan pelatihan model. |

## Prasyarat

- Docker & Docker Compose
- Git (opsional, hanya untuk clone)

## Instalasi & Menjalankan Backend dengan Docker Compose

1. Clone / unduh repositori ini.
2. Masuk ke direktori backend:
	 ```bash
	 cd student-depression/script_deployment
	 ```
3. Bangun image:
	 ```bash
	 docker compose build
	 ```
4. Jalankan container dalam mode daemon:
	 ```bash
	 docker compose up -d
	 ```
5. Backend siap pada `http://localhost:5001`.

**Tips Operasional:**

- Melihat log: `docker compose logs -f`
- Menghentikan layanan: `docker compose down`
- Menjalankan ulang setelah mengubah kode: `docker compose up -d --build`

## Struktur Layanan

- Bahasa: Python 3 + Flask
- Model: `model/model_adaboost.pkl`
- Scaler: `model/scaler.pkl`
- Fitur yang diharapkan: `model/feature_columns.json`

## API Reference

| Endpoint | Method | Deskripsi |
| --- | --- | --- |
| `/` | GET | Cek sambutan API. |
| `/health` | GET | Mengecek status layanan/model. |
| `/predict` | POST | Menerima payload mahasiswa dan menghasilkan prediksi depresi. |
| `/debug` | POST | Menampilkan detail preprocessing (berguna untuk troubleshooting input). |

### Contoh Payload `/predict`

```json
{
	"Age": 21,
	"Gender": "Female",
	"City": "Jakarta",
	"Profession": "Student",
	"Academic Pressure": 4,
	"Study Satisfaction": 2,
	"Sleep Duration": "5-6 hours",
	"Dietary Habits": "Unhealthy",
	"Degree": "Bachelor",
	"Have you ever had suicidal thoughts ?": "Yes",
	"Study Hours": 3,
	"Financial Stress": 4,
	"Family History of Mental Illness": "Yes"
}
```

### Contoh Permintaan menggunakan `curl`

```bash
curl -X POST \
	http://localhost:5001/predict \
	-H "Content-Type: application/json" \
	-d @example_request.json
```

### Contoh Respons

```json
{
	"success": true,
	"prediction": 1,
	"label": "Depresi",
	"confidence": 0.87,
	"probability": {
		"tidak_depresi": 0.13,
		"depresi": 0.87
	}
}
```

> Nilai `confidence` merupakan probabilitas tertinggi dari model.

## Debugging Input

- Gunakan endpoint `/debug` untuk melihat bagaimana setiap kolom diproses:

```bash
curl -X POST http://localhost:5001/debug \
	-H "Content-Type: application/json" \
	-d @example_request.json | jq
```

Output akan menampilkan input awal, hasil konversi numerik, serta daftar fitur setelah one-hot encoding. Ini memudahkan untuk memastikan nama kolom & kategori sudah sesuai dengan file `feature_columns.json`.

## Pengembangan Lokal Tanpa Docker (Opsional)

1. Pastikan Python 3.10+ tersedia dan buat virtual environment.
2. Instal dependensi:
	 ```bash
	 pip install -r script_deployment/requirements.txt
	 ```
3. Jalankan aplikasi:
	 ```bash
	 cd script_deployment
	 flask --app app.py run --host 0.0.0.0 --port 5001
	 ```

## Troubleshooting

- `ModuleNotFoundError`: pastikan semua dependensi dari `requirements.txt` terinstall.
- `KeyError` saat prediksi: periksa kembali nama kolom input agar sesuai dengan yang ada di `feature_columns.json`.
- Port sudah terpakai: ubah mapping port di `docker-compose.yml` atau hentikan proses lain yang memakai port 5001.

Selamat mencoba! Jika menemukan bug atau ingin menambahkan fitur, silakan buat issue atau pull request.
