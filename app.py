from flask import Flask, request, render_template, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configuración de la base de datos PostgreSQL (Render)
app.config['SQLALCHEMY_DATABASE_URI'] = "postgresql://crud_gimnasio_user:y46682QdsrMDLx0njciihCzkSJ0Kafqj@dpg-d3er7rumcj7s73dobvl0-a.oregon-postgres.render.com/crud_gimnasio"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Modelo Socio (cliente del gimnasio)
class Socio(db.Model):
    __tablename__ = "socios"
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Column(db.String(100), nullable=False)
    ap_paterno = db.Column(db.String(100), nullable=False)
    ap_materno = db.Column(db.String(100), nullable=False)
    membresia = db.Column(db.String(50), nullable=False)  # Ejemplo: Mensual, Anual
    telefono = db.Column(db.String(20), nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "ap_paterno": self.ap_paterno,
            "ap_materno": self.ap_materno,
            "membresia": self.membresia,
            "telefono": self.telefono
        }

# Ruta principal -> lista de socios
@app.route("/")
def index():
    socios = Socio.query.all()
    return render_template("index.html", socios=socios)

# Crear socio
@app.route("/socios/new", methods=["GET", "POST"])
def create_socio():
    if request.method == "POST":
        nombre = request.form["nombre"]
        ap_paterno = request.form["ap_paterno"]
        ap_materno = request.form["ap_materno"]
        membresia = request.form["membresia"]
        telefono = request.form["telefono"]

        nuevo_socio = Socio(
            nombre=nombre,
            ap_paterno=ap_paterno,
            ap_materno=ap_materno,
            membresia=membresia,
            telefono=telefono
        )
        db.session.add(nuevo_socio)
        db.session.commit()
        return redirect(url_for("index"))
    return render_template("create_socio.html")

# Actualizar socio
@app.route("/socios/update/<int:id>", methods=["GET", "POST"])
def update_socio(id):
    socio = Socio.query.get(id)
    if request.method == "POST":
        socio.nombre = request.form["nombre"]
        socio.ap_paterno = request.form["ap_paterno"]
        socio.ap_materno = request.form["ap_materno"]
        socio.membresia = request.form["membresia"]
        socio.telefono = request.form["telefono"]
        db.session.commit()
        return redirect(url_for("index"))
    return render_template("update_socio.html", socio=socio)

# Eliminar socio
@app.route("/socios/delete/<int:id>")
def delete_socio(id):
    socio = Socio.query.get(id)
    if socio:
        db.session.delete(socio)
        db.session.commit()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
