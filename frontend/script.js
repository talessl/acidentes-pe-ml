const API_URL = "http://127.0.0.1:8000/predict";

const form = document.getElementById("acidente-form");
const btnSubmit = document.getElementById("btn-submit");
const resultadoEl = document.getElementById("resultado");

const EXEMPLOS = {
  comFerimentos: {
    idade: 26,
    sexo: "M",
    condutor: "S",
    passageiro: "N",
    pedestre: "N",
    especie_veiculo: "MOTOCICLETA",
    cinto_seguranca: "NÃO",
    embreagues: "NÃO",
    periodo_dia: "NOITE",
  },
  semFerimentos: {
    idade: 40,
    sexo: "F",
    condutor: "S",
    passageiro: "N",
    pedestre: "N",
    especie_veiculo: "AUTOMOVEL",
    cinto_seguranca: "SIM",
    embreagues: "NÃO",
    periodo_dia: "MANHA",
  },
};

function preencherFormulario(dados) {
  Object.entries(dados).forEach(([campo, valor]) => {
    const input = form.elements.namedItem(campo);
    if (input) {
      input.value = String(valor);
    }
  });
  resultadoEl.className = "resultado oculto";
}

document
  .getElementById("btn-exemplo-ferimentos")
  .addEventListener("click", () => preencherFormulario(EXEMPLOS.comFerimentos));

document
  .getElementById("btn-exemplo-sem-ferimentos")
  .addEventListener("click", () => preencherFormulario(EXEMPLOS.semFerimentos));

function montarPayload() {
  const formData = new FormData(form);
  const payload = Object.fromEntries(formData.entries());
  payload.idade = Number(payload.idade);
  return payload;
}

function exibirResultado(texto, tipo) {
  resultadoEl.textContent = texto;
  resultadoEl.className = `resultado ${tipo}`;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();

  btnSubmit.disabled = true;
  btnSubmit.textContent = "Consultando modelo...";
  resultadoEl.className = "resultado oculto";

  try {
    const response = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(montarPayload()),
    });

    if (!response.ok) {
      const erro = await response.json().catch(() => ({}));
      throw new Error(erro.detail || `Erro HTTP ${response.status}`);
    }

    const data = await response.json();
    const classeCss =
      data.com_ferimentos === 1 ? "ferimentos" : "sem-ferimentos";
    exibirResultado(
      `Resultado (Classe ${data.com_ferimentos}): ${data.mensagem}`,
      classeCss,
    );
  } catch (err) {
    exibirResultado(
      `Não foi possível consultar a API. Verifique se o back-end está rodando em ${API_URL}. (${err.message})`,
      "erro",
    );
  } finally {
    btnSubmit.disabled = false;
    btnSubmit.textContent = "Prever Severidade";
  }
});
