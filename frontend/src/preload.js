const { contextBridge } = require("electron");

const API_BASE_URL = "http://127.0.0.1:8000/api";

async function request(path, options = {}) {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  const data = await response.json();
  if (!response.ok) {
    const message = data.erro || data.detail || "Nao foi possivel concluir a operacao.";
    throw new Error(message);
  }
  return data;
}

contextBridge.exposeInMainWorld("cnpjApi", {
  health: () => request("/health/"),
  historico: () => request("/consultas/"),
  consultar: (cnpj) =>
    request("/consultas/cnpj/", {
      method: "POST",
      body: JSON.stringify({ cnpj }),
    }),
});
