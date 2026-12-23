from flask import Flask, jsonify, request
app = Flask(__name__)

class Buku:
    def __init__(self, id, judul, penulis, tahun):
        self.id = id
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun
    def to_dict(self):
        return {"id": self.id, "judul": self.judul, "penulis": self.penulis, "tahun": self.tahun}

class Perpustakaan:
    def __init__(self):
        self.daftar_buku = []
        self.next_id = 1
        self.tambah("Laskar Pelangi", "Andrea Hirata", 2005)
        self.tambah("Bumi Manusia", "Pramoedya Ananta Toer", 1980)
    def get_all(self):
        return [b.to_dict() for b in self.daftar_buku]
    def get_by_id(self, id):
        for b in self.daftar_buku:
            if b.id == id:
                return b
        return None
    def tambah(self, judul, penulis, tahun):
        buku = Buku(self.next_id, judul, penulis, tahun)
        self.daftar_buku.append(buku)
        self.next_id += 1
        return buku
    def update(self, id, judul, penulis, tahun):
        buku = self.get_by_id(id)
        if buku:
            buku.judul = judul
            buku.penulis = penulis
            buku.tahun = tahun
            return buku
        return None
    def hapus(self, id):
        buku = self.get_by_id(id)
        if buku:
            self.daftar_buku.remove(buku)
            return True
        return False

perpus = Perpustakaan()

@app.route('/buku', methods=['POST'])
def create_buku():
    data = request.get_json()
    buku = perpus.tambah(data['judul'], data['penulis'], data['tahun'])
    return jsonify({"message": "Buku berhasil ditambah", "data": buku.to_dict()}), 201

@app.route('/buku', methods=['GET'])
def read_all():
    return jsonify(perpus.get_all())

@app.route('/buku/<int:id>', methods=['GET'])
def read_one(id):
    buku = perpus.get_by_id(id)
    if buku:
        return jsonify(buku.to_dict())
    return jsonify({"message": "Buku tidak ditemukan"}), 404

@app.route('/buku/<int:id>', methods=['PUT'])
def update_buku(id):
    data = request.get_json()
    buku = perpus.update(id, data['judul'], data['penulis'], data['tahun'])
    if buku:
        return jsonify({"message": "Buku berhasil diupdate", "data": buku.to_dict()})
    return jsonify({"message": "Buku tidak ditemukan"}), 404

@app.route('/buku/<int:id>', methods=['DELETE'])
def delete_buku(id):
    if perpus.hapus(id):
        return jsonify({"message": "Buku berhasil dihapus"})
    return jsonify({"message": "Buku tidak ditemukan"}), 404

if __name__ == '__main__':
    app.run(debug=True, port=5000)