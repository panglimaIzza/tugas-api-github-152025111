from flask import Flask, jsonify, request

app = Flask(__name__)

mahasiswa = [
    {"id": 1, "nama": "Budi", "nim": "152024001", "jurusan": "Informatika"},
    {"id": 2, "nama": "Sari", "nim": "152024002", "jurusan": "Informatika"}
]


# endpoint get all mahasiswa
@app.route("/mahasiswa", methods=["GET"])
def get_mahasiswa():
    return jsonify(mahasiswa), 200

# endpoint get 1 mahasiswa (by id)
@app.route("/mahasiswa/<int:id>", methods=["GET"])
def get_satu_mahasiswa(id):
    for mhs in mahasiswa:
        if mhs["id"] == id:
            return jsonify(mhs), 200
        return jsonify({"message": "Mahasiswa tidak ditemukan"}), 404

