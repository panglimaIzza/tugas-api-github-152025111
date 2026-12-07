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


#endpoint post nambah mahasiswa
@app.route("/mahasiswa", methods=["POST"])
def post_tambah_mahasiswa():
    data = request.get_json()
    if not data or not data.get ("nama") or not data.get("nim") or not data.get("jurusan"):
        return jsonify({"message": "Data tidak lengkap"}), 400

    id_baru = mahasiswa[-1]["id"] + 1 if mahasiswa else 1

    mhs_baru = {
        "id": id_baru,
        "nama": data["nama"],
        "nim": data["nim"],
        "jurusan": data.get("jurusan")
    }

    mahasiswa.append(mhs_baru)
    return jsonify(mhs_baru), 201


#endpoint update mahasiswa 
@app.route("/mahasiswa/<int:id>", methods=["PUT"])
def update_mahasiswa(id):
    data = request.get_json()
    for mhs in mahasiswa:
        if mhs["id"] == id:
            mhs["nama"] = data.get("nama", mhs["nama"])
            mhs["nim"] = data.get("nim", mhs["nim"])
            mhs["jurusan"] = data.get("jurusan", mhs["jurusan"])
            return jsonify(mhs), 200
    return jsonify({"message": "Mahasiswa tidak ditemukan"}), 404


@app.route("/mahasiswa/<int:id>", methods=["DELETE"])
def delete_mahasiswa(id):
    for i, mhs in enumerate(mahasiswa):
        if mhs["id"] == id:
            mahasiswa.pop(i)
            return jsonify({"message": "Mahasiswa berhasil dihapus"}), 200
    return jsonify({"message": "Mahasiswa tidak ditemukan"}), 404


if __name__ == "__main__":
    app.run(debug=True)

