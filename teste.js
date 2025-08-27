
const btn = document.getElementById("menu-toggle");
const menu = document.getElementById("menu");
const overlay = document.getElementById("overlay");

btn.addEventListener("click", () => {
  menu.classList.toggle("ativo");
  overlay.classList.toggle("ativo");
});

overlay.addEventListener("click", () => {
  menu.classList.remove("ativo");
  overlay.classList.remove("ativo");
});
