from flask import Flask, render_template, request, redirect, url_for
from models import db, Barang
import controllers

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

with app.app_context():
    db.create_all()

# ROUTES
@app.route('/')
def index():
    return controllers.get_all_barang()

@app.route('/barang/<int:id>')
def detail(id):
    return controllers.get_barang(id)

@app.route('/tambah', methods=['GET', 'POST'])
def tambah():
    return controllers.add_barang()

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    return controllers.update_barang(id)

@app.route('/hapus/<int:id>')
def hapus(id):
    return controllers.delete_barang(id)

if __name__ == '__main__':
    app.run(debug=True)
