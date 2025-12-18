* **Nama** : Rossa Queena Innaka Prasetiya
* **NIM** : A11.2023.15318

# Klastering Pelanggan Menggunakan Algoritma K-Means

## Judul Proyek

**Segmentasi Pelanggan Mall Menggunakan Algoritma K-Means Clustering**

---

## Deskripsi Proyek

Proyek ini bertujuan untuk melakukan klastering (pengelompokan) pelanggan mall menggunakan algoritma **K-Means**, yang merupakan salah satu metode *unsupervised learning*. Dengan klastering ini, pelanggan dapat dikelompokkan berdasarkan kemiripan karakteristik demografis dan perilaku belanja.

Dataset yang digunakan berisi informasi pelanggan seperti jenis kelamin, usia, pendapatan tahunan, dan skor pengeluaran. Hasil klastering diharapkan dapat memberikan gambaran segmentasi pelanggan yang berbeda-beda.

---

## Dataset

Dataset yang digunakan adalah dataset **Mall Customers**, dengan format file CSV.

### Kolom Dataset:

* **CustomerID** : ID unik pelanggan
* **Gender** : Jenis kelamin pelanggan
* **Age** : Usia pelanggan
* **Annual Income (k$)** : Pendapatan tahunan pelanggan (dalam ribuan dolar)
* **Spending Score (1–100)** : Skor perilaku belanja pelanggan

Kolom `CustomerID` tidak digunakan dalam proses klastering karena tidak berpengaruh terhadap pengelompokan data.

---

## Metode yang Digunakan

### 1. Preprocessing Data

* Menghapus kolom ID
* Mengubah data kategorikal (Gender) menjadi numerik
* Melakukan standarisasi data menggunakan **StandardScaler** agar setiap fitur memiliki skala yang sama

### 2. Penentuan Jumlah Cluster

Jumlah cluster ditentukan menggunakan **Elbow Method**, dengan mengamati perubahan nilai *inertia* untuk beberapa jumlah cluster.

### 3. K-Means Clustering

Algoritma K-Means digunakan untuk mengelompokkan data pelanggan ke dalam beberapa cluster berdasarkan kemiripan fitur.

### 4. Evaluasi Model

Evaluasi kualitas klaster dilakukan menggunakan **Silhouette Score**. Nilai silhouette yang mendekati 1 menunjukkan bahwa klaster terbentuk dengan baik.

### 5. Visualisasi

Visualisasi hasil klastering dilakukan menggunakan **Principal Component Analysis (PCA)** untuk mereduksi dimensi data menjadi dua dimensi sehingga dapat ditampilkan dalam bentuk grafik scatter.

---

## Tools dan Library

Proyek ini menggunakan bahasa pemrograman **Python** dengan library:

* pandas
* numpy
* scikit-learn
* matplotlib

---

## Cara Menjalankan Program

### Menjalankan Notebook (.ipynb)

1. Buka file `clustering_kmeans.ipynb` menggunakan VS Code atau Jupyter Notebook
2. Pastikan kernel Python sudah aktif
3. Jalankan setiap cell secara berurutan dari atas ke bawah

### Menjalankan Script Python (.py)

Gunakan perintah berikut di terminal:

```bash
python clustering_kmeans.py
```

---

## Output Program

* Dataset dengan tambahan kolom **Cluster**
* Nilai **Silhouette Score**
* Grafik Elbow Method
* Grafik visualisasi klaster menggunakan PCA

---

## Kesimpulan Singkat

Berdasarkan hasil klastering menggunakan algoritma K-Means, pelanggan mall dapat dikelompokkan ke dalam beberapa segmen yang memiliki karakteristik berbeda. Segmentasi ini dapat dimanfaatkan untuk strategi pemasaran yang lebih tepat sasaran dan efisien.

---

## Catatan

Jumlah cluster dapat diubah sesuai kebutuhan dengan memodifikasi parameter `n_clusters` pada kode K-Means.
