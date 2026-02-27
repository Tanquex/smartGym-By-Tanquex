/* ============================================================
   SmartGym AI — JavaScript Principal
============================================================ */

// ── Modo oscuro ──────────────────────────────────────────────
const THEME_KEY = "smartgym-theme";
const toggleBtn = document.getElementById("theme-toggle");
const root = document.documentElement;

function applyTheme(theme) {
  root.setAttribute("data-theme", theme);
  if (toggleBtn) toggleBtn.textContent = theme === "dark" ? "☀️" : "🌙";
  localStorage.setItem(THEME_KEY, theme);
}

(function initTheme() {
  const saved = localStorage.getItem(THEME_KEY) || "light";
  applyTheme(saved);
})();

if (toggleBtn) {
  toggleBtn.addEventListener("click", () => {
    const current = root.getAttribute("data-theme");
    applyTheme(current === "dark" ? "light" : "dark");
  });
}


// ── Auto-cerrar alertas ──────────────────────────────────────
document.querySelectorAll(".alert").forEach((el) => {
  setTimeout(() => {
    el.style.transition = "opacity .4s, max-height .4s";
    el.style.opacity = "0";
    el.style.maxHeight = "0";
    el.style.overflow = "hidden";
    setTimeout(() => el.remove(), 400);
  }, 4000);
});


// ── Tabs ─────────────────────────────────────────────────────
document.querySelectorAll(".tabs").forEach((tabGroup) => {
  tabGroup.querySelectorAll(".tab-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const target = btn.dataset.tab;
      const container = tabGroup.closest("[data-tab-container]") || document;
      tabGroup.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("active"));
      container.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));
      btn.classList.add("active");
      const panel = container.querySelector(`[data-tab-panel="${target}"]`);
      if (panel) panel.classList.add("active");
    });
  });
});


// ── Option cards (radio visual) ──────────────────────────────
document.querySelectorAll(".option-card").forEach((card) => {
  const radio = card.querySelector('input[type="radio"]');
  if (radio) {
    card.addEventListener("click", () => {
      const name = radio.name;
      document.querySelectorAll(`input[name="${name}"]`).forEach((r) => {
        r.closest(".option-card")?.classList.remove("selected");
      });
      radio.checked = true;
      card.classList.add("selected");
    });
    if (radio.checked) card.classList.add("selected");
  }
});


// ── Chat Bot ─────────────────────────────────────────────────
const chatToggle = document.getElementById("chat-toggle");
const chatBox = document.getElementById("chat-box");
const chatInput = document.getElementById("chat-input");
const chatSend = document.getElementById("chat-send");
const chatMessages = document.getElementById("chat-messages");
let chatHistory = [];
let chatOpen = false;

if (chatToggle && chatBox) {
  chatToggle.addEventListener("click", () => {
    chatOpen = !chatOpen;
    chatBox.classList.toggle("open", chatOpen);
    chatToggle.querySelector(".badge-notif")?.remove();
    if (chatOpen && chatInput) chatInput.focus();
  });
}

function appendMsg(text, role) {
  if (!chatMessages) return;
  const msg = document.createElement("div");
  msg.className = `msg ${role}`;
  const avatarHTML = role === "assistant"
    ? `<div class="msg-avatar">🤖</div>`
    : `<div class="msg-avatar">👤</div>`;
  msg.innerHTML = `${avatarHTML}<div class="msg-bubble">${escapeHTML(text)}</div>`;
  chatMessages.appendChild(msg);
  chatMessages.scrollTop = chatMessages.scrollHeight;
}

function escapeHTML(str) {
  return str.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/\n/g, "<br>");
}

function showTyping() {
  if (!chatMessages) return null;
  const el = document.createElement("div");
  el.className = "msg assistant typing-msg";
  el.innerHTML = `<div class="msg-avatar">🤖</div><div class="typing-indicator"><span class="typing-dot"></span><span class="typing-dot"></span><span class="typing-dot"></span></div>`;
  chatMessages.appendChild(el);
  chatMessages.scrollTop = chatMessages.scrollHeight;
  return el;
}

async function sendMessage() {
  if (!chatInput || !chatSend) return;
  const text = chatInput.value.trim();
  if (!text) return;

  chatInput.value = "";
  chatSend.disabled = true;
  appendMsg(text, "user");

  const typing = showTyping();

  try {
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json", "X-CSRFToken": getCSRF() },
      body: JSON.stringify({ message: text, history: chatHistory }),
    });
    const data = await res.json();
    typing?.remove();
    const reply = data.response || "Lo siento, no pude procesar tu mensaje.";
    appendMsg(reply, "assistant");
    chatHistory.push({ role: "user", content: text });
    chatHistory.push({ role: "assistant", content: reply });
    if (chatHistory.length > 20) chatHistory = chatHistory.slice(-20);
  } catch {
    typing?.remove();
    appendMsg("Error de conexión. Intenta de nuevo.", "assistant");
  } finally {
    chatSend.disabled = false;
    chatInput.focus();
  }
}

if (chatSend) chatSend.addEventListener("click", sendMessage);
if (chatInput) {
  chatInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); sendMessage(); }
  });
}

function getCSRF() {
  return document.querySelector('meta[name="csrf-token"]')?.content || "";
}


// ── Confirmar eliminación ────────────────────────────────────
document.querySelectorAll("[data-confirm]").forEach((el) => {
  el.addEventListener("click", (e) => {
    if (!confirm(el.dataset.confirm)) e.preventDefault();
  });
});


// ── Rutina form: loading state ───────────────────────────────
const generateForm = document.getElementById("generate-form");
const generateBtn = document.getElementById("generate-btn");
if (generateForm && generateBtn) {
  generateForm.addEventListener("submit", () => {
    generateBtn.disabled = true;
    generateBtn.innerHTML = `<div class="spinner"></div> Generando rutina...`;
  });
}
