(() => {
  const year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();
  const form = document.getElementById("brief-form");
  const status = document.getElementById("form-status");
  if (!form || !status) return;
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    if (!form.reportValidity()) return;
    const email = window.CREATIVE_CONFIG?.contactEmail?.trim();
    if (!email || email === "your-business-email@example.com" || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      status.textContent = "O formulário está pronto, mas o endereço profissional de recebimento ainda precisa ser configurado.";
      status.className = "error";
      return;
    }
    const data = new FormData(form);
    const subject = encodeURIComponent("Solicitação de orçamento — " + data.get("service"));
    const body = encodeURIComponent([
      "NOVA SOLICITAÇÃO DE ORÇAMENTO", "",
      "Nome: " + data.get("name"),
      "Empresa: " + (data.get("business") || "Não informado"),
      "Contato: " + data.get("reply"),
      "Serviço: " + data.get("service"), "",
      "Projeto:", data.get("details") || "Não informado", "",
      "Revise esta mensagem antes de enviar."
    ].join("\n"));
    status.textContent = "Abrindo o aplicativo de e-mail para você revisar e enviar a solicitação.";
    status.className = "success";
    window.location.href = "mailto:" + encodeURIComponent(email) + "?subject=" + subject + "&body=" + body;
  });
})();