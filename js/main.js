/* =====================================================
   Luis Dev | Portfólio
   Tudo em JavaScript puro, sem bibliotecas.
   ===================================================== */

// Número do WhatsApp: só dígitos, com 55 (Brasil) + DDD + número.
// Para trocar o número, mude aqui e nos links wa.me do index.html.
const WHATSAPP = "5512992498702";

// Marca que o JavaScript está ligado (o CSS usa isso para as animações).
document.documentElement.classList.add("js");

// ---------- Menu no celular ----------
const menuBtn = document.getElementById("menuBtn");
const menu = document.getElementById("menu");

function alternarMenu(abrir) {
  if (!menu || !menuBtn) return;
  const aberto = typeof abrir === "boolean" ? abrir : !menu.classList.contains("aberto");
  menu.classList.toggle("aberto", aberto);
  menuBtn.setAttribute("aria-expanded", String(aberto));
  menuBtn.setAttribute("aria-label", aberto ? "Fechar menu" : "Abrir menu");
}

if (menuBtn && menu) menuBtn.addEventListener("click", () => alternarMenu());

// Fecha o menu ao escolher um item ou apertar Esc.
if (menu) menu.addEventListener("click", (e) => {
  if (e.target.closest("a")) alternarMenu(false);
});
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape") alternarMenu(false);
});

// ---------- Aparecer ao rolar a página ----------
const itens = document.querySelectorAll(".revelar");

if ("IntersectionObserver" in window) {
  const observador = new IntersectionObserver(
    (entradas) => {
      entradas.forEach((entrada) => {
        if (entrada.isIntersecting) {
          entrada.target.classList.add("visivel");
          observador.unobserve(entrada.target);
        }
      });
    },
    { threshold: 0.12 }
  );
  itens.forEach((el) => observador.observe(el));
} else {
  // Navegador antigo: mostra tudo de uma vez.
  itens.forEach((el) => el.classList.add("visivel"));
}

// ---------- Formulário: monta a mensagem e abre o WhatsApp ----------
const form = document.getElementById("form");
const erro = document.getElementById("erro");

if (form) form.addEventListener("submit", (e) => {
  e.preventDefault();

  const nome = form.nome.value.trim();
  const tipo = form.tipo.value;
  const msg = form.msg.value.trim();

  if (nome.length < 2) {
    erro.textContent = "Digite o seu nome para eu saber com quem estou falando.";
    form.nome.focus();
    return;
  }
  erro.textContent = "";

  let texto = `Olá, Luis! Meu nome é ${nome}.`;
  if (tipo) texto += `\nMeu negócio: ${tipo}.`;
  if (msg) texto += `\nPreciso de: ${msg}`;
  texto += "\n\nVi o seu site e gostaria de um orçamento.";

  const url = `https://wa.me/${WHATSAPP}?text=${encodeURIComponent(texto)}`;
  window.open(url, "_blank", "noopener");
});

// Mensagem pronta no botão principal do topo.
const ctaZap = document.getElementById("ctaZap");
if (ctaZap) {
  const base = "Olá, Luis! Vi o seu site e gostaria de um orçamento.";
  ctaZap.href = `https://wa.me/${WHATSAPP}?text=${encodeURIComponent(base)}`;
}

// ---------- Ano do rodapé ----------
document.getElementById("ano").textContent = new Date().getFullYear();
