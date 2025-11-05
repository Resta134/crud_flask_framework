from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Barang(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100), nullable=False)
    harga = db.Column(db.Float, nullable=False)
    stok = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f'<Barang {self.nama}>'
