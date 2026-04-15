document.addEventListener('DOMContentLoaded', () => {

  console.log("🔥 animación + mapa funcionando");

  // 🔥 ANIMACIÓN
  const elements = document.querySelectorAll('.fade-up');

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('active');
      }
    });
  }, { threshold: 0.2 });

  elements.forEach(el => observer.observe(el));


  // 🔥 MAPA
  const lat = -13.0761;
  const lng = -76.3864;

  const mapElement = document.getElementById('map');

  // 👉 evita error si el div no existe
  if (mapElement) {

    const map = L.map('map', {
      scrollWheelZoom: false,
      zoomControl: false
    }).setView([lat, lng], 14);

    L.tileLayer('https://tiles.stadiamaps.com/tiles/alidade_smooth_dark/{z}/{x}/{y}{r}.png')
      .addTo(map);

    const customIcon = L.divIcon({
      html: '🌸',
      className: 'custom-marker'
    });

    L.marker([lat, lng], { icon: customIcon })
      .addTo(map)
      .bindPopup("<b>Tuta Wayta</b><br>Cañete, Lima")
      .openPopup();

  }

});