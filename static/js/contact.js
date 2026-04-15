document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("contactForm");
  const button = form.querySelector("button");

  form.addEventListener("submit", function (e) {
    e.preventDefault();

    const nombre = this.nombre.value.trim();
    const correo = this.correo.value.trim();
    const telefono = this.telefono.value.trim();
    const mensaje = this.mensaje.value.trim();

    // VALIDACIONES
    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    // ✅ SOLO 9 DÍGITOS EXACTOS
    const phonePattern = /^\d{9}$/;

    if (!nombre || !correo || !telefono || !mensaje) {
      alert("❌ Completa todos los campos");
      return;
    }

    if (!emailPattern.test(correo)) {
      alert("❌ Correo inválido");
      return;
    }

    if (!phonePattern.test(telefono)) {
      alert("❌ Teléfono inválido: debe tener exactamente 9 dígitos");
      return;
    }

    // efecto botón
    button.innerText = "Enviando...";
    button.disabled = true;

    setTimeout(() => {
      form.submit();
    }, 800);
  });
});