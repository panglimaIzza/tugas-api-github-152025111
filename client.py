import requests

BASE_URL = "http://127.0.0.1:5000/mahasiswa"

def ambil_semua():
    try:
        respons = requests.get(BASE_URL, timeout=10)
        if respons.status_code == 200:
            data = respons.json()
            print("\n=== Daftar Mahasiswa ===")
            if not data:
                print("Data kosong.")
            for mhs in data:
                print(f"ID: {mhs['id']} | Nama: {mhs['nama']} | NIM: {mhs['nim']} | Jurusan: {mhs['jurusan']}")
        else:
            print(f"Gagal mengambil data. Status code: {respons.status_code}")
    except requests.exceptions.RequestException:
        print("\n[Error] Server API belum berjalan atau tidak dapat dihubungi.")

def ambil_satu(id_mhs):
    try:
        respons = requests.get(f"{BASE_URL}/{id_mhs}", timeout=10)
        if respons.status_code == 200:
            mhs = respons.json()
            print("\n=== Detail Mahasiswa ===")
            print(f"ID      : {mhs['id']}")
            print(f"Nama    : {mhs['nama']}")
            print(f"NIM     : {mhs['nim']}")
            print(f"Jurusan : {mhs['jurusan']}")
        elif respons.status_code == 404:
            print("\nData mahasiswa tidak ditemukan.")
        else:
            print(f"\nTerjadi kesalahan. Status code: {respons.status_code}")
    except requests.exceptions.RequestException:
        print("\n[Error] Server API belum berjalan atau tidak dapat dihubungi.")

def tambah_data():
    nama = input("Masukkan Nama    : ")
    nim = input("Masukkan NIM     : ")
    jurusan = input("Masukkan Jurusan : ")
    
    payload = {"nama": nama, "nim": nim, "jurusan": jurusan}
    try:
        respons = requests.post(BASE_URL, json=payload, timeout=10)
        if respons.status_code == 201:
            mhs = respons.json()
            print(f"\nBerhasil menambahkan {mhs['nama']} (ID: {mhs['id']})!")
        elif respons.status_code == 400:
            print("\nGagal: Nama dan NIM tidak boleh kosong.")
        else:
            print(f"\nGagal menambah data. Status code: {respons.status_code}")
    except requests.exceptions.RequestException:
        print("\n[Error] Server API belum berjalan atau tidak dapat dihubungi.")

def ubah_data(id_mhs):
    nama = input("Masukkan Nama baru (kosongkan jika tidak diubah)    : ")
    nim = input("Masukkan NIM baru (kosongkan jika tidak diubah)     : ")
    jurusan = input("Masukkan Jurusan baru (kosongkan jika tidak diubah) : ")
    
    payload = {}
    if nama:
        payload["nama"] = nama
    if nim:
        payload["nim"] = nim
    if jurusan:
        payload["jurusan"] = jurusan

    try:
        respons = requests.put(f"{BASE_URL}/{id_mhs}", json=payload, timeout=10)
        if respons.status_code == 200:
            mhs = respons.json()
            print(f"\nBerhasil memperbarui data ID {mhs['id']} ({mhs['nama']})!")
        elif respons.status_code == 404:
            print("\nData mahasiswa tidak ditemukan.")
        else:
            print(f"\nGagal memperbarui data. Status code: {respons.status_code}")
    except requests.exceptions.RequestException:
        print("\n[Error] Server API belum berjalan atau tidak dapat dihubungi.")

def hapus_data(id_mhs):
    try:
        respons = requests.delete(f"{BASE_URL}/{id_mhs}", timeout=10)
        if respons.status_code == 200:
            print("\nData mahasiswa berhasil dihapus.")
        elif respons.status_code == 404:
            print("\nData mahasiswa tidak ditemukan.")
        else:
            print(f"\nGagal menghapus data. Status code: {respons.status_code}")
    except requests.exceptions.RequestException:
        print("\n[Error] Server API belum berjalan atau tidak dapat dihubungi.")

def menu():
    while True:
        print("\n--- MENU DATA MAHASISWA ---")
        print("1. Lihat semua mahasiswa (GET)")
        print("2. Cari mahasiswa berdasarkan id (GET)")
        print("3. Tambah mahasiswa (POST)")
        print("4. Perbarui mahasiswa (PUT)")
        print("5. Hapus mahasiswa (DELETE)")
        print("6. Keluar")
        
        pilihan = input("Pilih menu (1-6): ")
        
        if pilihan == "1":
            ambil_semua()
        elif pilihan == "2":
            id_mhs = input("Masukkan ID mahasiswa: ")
            ambil_satu(id_mhs)
        elif pilihan == "3":
            tambah_data()
        elif pilihan == "4":
            id_mhs = input("Masukkan ID mahasiswa yang akan diubah: ")
            ubah_data(id_mhs)
        elif pilihan == "5":
            id_mhs = input("Masukkan ID mahasiswa yang akan dihapus: ")
            hapus_data(id_mhs)
        elif pilihan == "6":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")

if __name__ == "__main__":
    menu()