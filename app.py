from flask import Flask, render_template, request, redirect, flash
from flask_mail import Mail, Message

app = Flask(__name__)
app.secret_key = "supersecretkey"

# =========================
# 📩 CONFIG CORREO
# =========================
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'jorge.vilcapuma.t@vallegrande.edu.pe'
app.config['MAIL_PASSWORD'] = 'cojfnqbghdcvvqzk'
app.config['MAIL_DEFAULT_SENDER'] = 'jorge.vilcapuma.t@vallegrande.edu.pe'

mail = Mail(app)

# =========================
# 🏠 PÁGINAS
# =========================
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/productos")
def productos():
    return render_template("productos.html")


@app.route("/nosotros")
def nosotros():
    return render_template("nosotros.html")


@app.route("/detalles")
def detalles():
    return render_template("detalles.html")


# =========================
# 📩 CONTACTO (SOLO CORREO)
# =========================
@app.route("/contacto", methods=["GET", "POST"])
def contacto():

    if request.method == "POST":

        nombre = request.form.get("nombre")
        correo = request.form.get("correo")
        telefono = request.form.get("telefono")
        mensaje = request.form.get("mensaje")

        # VALIDACIÓN
        if not nombre or not correo or not telefono or not mensaje:
            flash("❌ Completa todos los campos.", "error")
            return redirect("/contacto")

        try:
            # 📩 ENVIAR CORREO
            msg = Message(
                subject=f"🌸 Nuevo contacto - {nombre}",
                recipients=["jorge.vilcapuma.t@vallegrande.edu.pe"]
            )

          # 🔥 CORRECCIÓN: ESTO DEBE IR INDENTADO
            msg.html = f"""
<div style="font-family: Arial, sans-serif; background:#f4f4f4; padding:30px;">
  <div style="max-width:600px; margin:auto; background:white; border-radius:12px; overflow:hidden; box-shadow:0 10px 25px rgba(0,0,0,0.1);">

    <div style="background:#b90060; color:white; padding:25px; text-align:center;">
      <h1 style="margin:0;">🌸 Tuta Wayta</h1>
      <p style="margin:5px 0 0;">Nuevo mensaje de contacto</p>
    </div>

    <div style="padding:25px;">
      <h2 style="color:#333;">Detalles del cliente</h2>

      <p><strong>👤 Nombre:</strong> {nombre}</p>
      <p><strong>📧 Correo:</strong> {correo}</p>
      <p><strong>📞 Teléfono:</strong> {telefono}</p>

      <hr style="margin:20px 0;">

      <h3 style="color:#333;">💬 Mensaje</h3>

      <div style="background:#f9f9f9; padding:15px; border-radius:8px;">
        {mensaje}
      </div>

      <br>

      <a href="mailto:{correo}" 
         style="display:inline-block; background:#b90060; color:white; padding:12px 20px; border-radius:8px; text-decoration:none; font-weight:bold;">
         ✉️ Responder
      </a>
    </div>

    <div style="background:#fafafa; padding:15px; text-align:center; font-size:12px; color:#777;">
      © 2026 Tuta Wayta - Sistema de contacto
    </div>

  </div>
</div>
"""

            mail.send(msg)

            flash("✅ Mensaje enviado correctamente.", "success")

        except Exception as e:
            print(e)
            flash("❌ Error al enviar mensaje.", "error")

        return redirect("/contacto")

    return render_template("contacto.html")


# =========================
# 🚀 RUN SERVER
# =========================
if __name__ == "__main__":
    app.run(debug=True)