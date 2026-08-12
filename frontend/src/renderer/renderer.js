const form = document.querySelector("#form");
const input = document.querySelector("#cnpj");
const message = document.querySelector("#message");
const statusBadge = document.querySelector("#status");
const result = document.querySelector("#result");
const history = document.querySelector("#history");
const refresh = document.querySelector("#refresh");

const fields = {
  razaoSocial: document.querySelector("#razaoSocial"),
  nomeFantasia: document.querySelector("#nomeFantasia"),
  situacao: document.querySelector("#situacao"),
};

function onlyDigits(value) {
  return value.replace(/\D/g, "");
}

function formatCnpj(value) {
  const digits = onlyDigits(value).slice(0, 14);
  return digits
    .replace(/^(\d{2})(\d)/, "$1.$2")
    .replace(/^(\d{2})\.(\d{3})(\d)/, "$1.$2.$3")
    .replace(/\.(\d{3})(\d)/, ".$1/$2")
    .replace(/(\d{4})(\d)/, "$1-$2");
}

function showMessage(text, tone = "neutral") {
  message.textContent = text;
  message.dataset.tone = tone;
}

function renderResult(item) {
  const dados = item.raw_response?.dados || {};
  fields.razaoSocial.textContent = item.razao_social || "Nao informado";
  fields.nomeFantasia.textContent = item.nome_fantasia || "Nao informado";
  fields.situacao.textContent = dados.situacao || item.status || "Nao informado";
  result.classList.remove("hidden");
}

function renderHistory(items) {
  history.innerHTML = "";
  if (!items.length) {
    history.innerHTML = '<p class="empty">Nenhuma consulta registrada.</p>';
    return;
  }

  for (const item of items) {
    const row = document.createElement("article");
    row.className = "history-item";
    row.innerHTML = `
      <div>
        <strong>${item.razao_social || item.cnpj}</strong>
        <span>${formatCnpj(item.cnpj)} - ${item.nome_fantasia || "Sem fantasia"}</span>
      </div>
      <span class="pill ${item.status === "sucesso" ? "ok" : "error"}">${item.status}</span>
    `;
    history.appendChild(row);
  }
}

async function loadHistory() {
  const items = await window.cnpjApi.historico();
  renderHistory(items);
}

async function checkApi() {
  try {
    await window.cnpjApi.health();
    statusBadge.textContent = "API conectada";
    statusBadge.dataset.tone = "ok";
    await loadHistory();
  } catch (error) {
    statusBadge.textContent = "API offline";
    statusBadge.dataset.tone = "error";
    showMessage("Inicie o backend Django em http://127.0.0.1:8000.", "error");
  }
}

input.addEventListener("input", () => {
  input.value = formatCnpj(input.value);
});

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const cnpj = onlyDigits(input.value);
  showMessage("Consultando...", "neutral");

  try {
    const item = await window.cnpjApi.consultar(cnpj);
    renderResult(item);
    await loadHistory();
    showMessage("Consulta finalizada.", "ok");
  } catch (error) {
    showMessage(error.message, "error");
  }
});

refresh.addEventListener("click", async () => {
  try {
    await loadHistory();
  } catch (error) {
    showMessage(error.message, "error");
  }
});

checkApi();
