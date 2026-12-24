let currentLang = localStorage.getItem("soilcare-language") || "en";
function applyLanguage() {
  document.documentElement.lang = currentLang;
  document.querySelectorAll("[data-en][data-te]").forEach(el => {
    const value = el.getAttribute(currentLang === "te" ? "data-te" : "data-en");
    if (value !== null) el.textContent = value;
  });
  const button = document.getElementById("langButton");
  if (button) button.textContent = currentLang === "en" ? "తెలుగు" : "English";
}
function toggleLanguage() {
  currentLang = currentLang === "en" ? "te" : "en";
  localStorage.setItem("soilcare-language", currentLang);
  applyLanguage();
}
document.addEventListener("DOMContentLoaded", applyLanguage);
