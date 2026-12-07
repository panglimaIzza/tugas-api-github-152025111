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