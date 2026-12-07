Nama : Panglima Izzal Haq
Nim : 152025111

Deskripsi : Program ini merupakan implementasi REST API sederhana menggunakan Python (Flask) untuk mengelola data mahasiswa (CRUD) yang disimpan di dalam list Python, serta program client berbasis terminal menggunakan library `requests` untuk mengakses dan mengelola data melalui API tersebut.

Daftar Endpoint API : 

GET /mahasiswa
Fungsi: Menampilkan semua data mahasiswa.
Status Code: 200

GET /mahasiswa/
Fungsi: Menampilkan detail satu mahasiswa berdasarkan ID.
Status Code: 200, 404

POST /mahasiswa
Fungsi: Menambahkan data mahasiswa baru (JSON body).
Status Code: 201, 400

PUT /mahasiswa/
Fungsi: Memperbarui data mahasiswa berdasarkan ID.
Status Code: 200, 404

DELETE /mahasiswa/
Fungsi: Menghapus data mahasiswa berdasarkan ID.
Status Code: 200, 404

Cara Menjalankan Program : 

Aktifkan Virtual Environment & Install Library:

python -m venv venv
venv\Scripts\activate
pip install flask requests