let carrito = 0;

function agregarAlCarrito() {
  carrito++;
  document.getElementById("cart-count").textContent = carrito;
}

function initCarrito() {
  document.querySelectorAll(".add-btn").forEach((btn) => {
    btn.addEventListener("click", agregarAlCarrito);
  });
}

function initMenuToggle() {
  const toggle = document.getElementById("menu-toggle");
  const list = document.getElementById("categories-list");
  toggle.addEventListener("click", () => list.classList.toggle("open"));
}

function initHeroSlider() {
  const slides = document.querySelectorAll(".hero-slide");
  let actual = 0;

  function mostrar(indice) {
    slides.forEach((s) => s.classList.remove("active"));
    slides[indice].classList.add("active");
  }

  function siguiente() {
    actual = (actual + 1) % slides.length;
    mostrar(actual);
  }

  function anterior() {
    actual = (actual - 1 + slides.length) % slides.length;
    mostrar(actual);
  }

  document.getElementById("hero-next").addEventListener("click", siguiente);
  document.getElementById("hero-prev").addEventListener("click", anterior);

  setInterval(siguiente, 5000);
}

document.addEventListener("DOMContentLoaded", () => {
  initCarrito();
  initMenuToggle();
  initHeroSlider();
});
