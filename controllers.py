from flask import render_template, request, redirect, url_for
from models import db, Barang

def get_all_barang():
    barangs = Barang.query.all()
    return render_template('index.html', barangs=barangs)

def get_barang(id):
    barang = Barang.query.get_or_404(id)
    return render_template('detail.html', barang=barang)

def add_barang():
    if request.method == 'POST':
        nama = request.form['nama']
        harga = request.form['harga']
        stok = request.form['stok']
        barang = Barang(nama=nama, harga=float(harga), stok=int(stok))
        db.session.add(barang)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add.html')

def update_barang(id):
    barang = Barang.query.get_or_404(id)
    if request.method == 'POST':
        barang.nama = request.form['nama']
        barang.harga = request.form['harga']
        barang.stok = request.form['stok']
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('edit.html', barang=barang)

def delete_barang(id):
    barang = Barang.query.get_or_404(id)
    db.session.delete(barang)
    db.session.commit()
    return redirect(url_for('index'))
