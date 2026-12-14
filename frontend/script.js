const API_URL = "http://127.0.0.1:8000/predict";

const form = document.getElementById("acidente-form");
const btnSubmit = document.getElementById("btn-submit");
const resultadoEl = document.getElementById("resultado");

const papelSelect = form.elements.namedItem("papel_envolvido");
const veiculoSelect = form.elements.namedItem("especie_veiculo");
const cintoSelect = form.elements.namedItem("cinto_seguranca");
const avisoPedestre = document.getElementById("aviso-pedestre");

const EXEMPLOS = {
  comFerimentos: {
    idade: 26,
    sexo: "M",
    papel_envolvido: "condutor",
    especie_veiculo: "MOTOCICLETA",
    cinto_seguranca: "NÃO",
    embreagues: "NÃO",
    periodo_dia: "NOITE",
  },
  semFerimentos: {
    idade: 40,
    sexo: "F",
    papel_envolvido: "condutor",
    especie_veiculo: "AUTOMOVEL",
    cinto_seguranca: "SIM",
    embreagues: "NÃO",
    periodo_dia: "MANHA",
  },
};

function atualizarCamposPorPapel() {
  const ehPedestre = papelSelect.value === "pedestre";

  if (ehPedestre) {
    veiculoSelect.value = "OUTROS";
    cintoSelect.value = "NÃO";
  }

  veiculoSelect.disabled = ehPedestre;
  cintoSelect.disabled = ehPedestre;
  avisoPedestre.classList.toggle("oculto", !ehPedestre);
}

papelSelect.addEventListener("change", atualizarCamposPorPapel);

function preencherFormulario(dados) {
  Object.entries(dados).forEach(([campo, valor]) => {
    const input = form.elements.namedItem(campo);
    if (input) {
      input.value = String(valor);
    }
  });
  atualizarCamposPorPapel();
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
  const dados = Object.fromEntries(formData.entries());
  const papel = dados.papel_envolvido;
  const ehPedestre = papel === "pedestre";

  return {
    idade: Number(dados.idade),
    sexo: dados.sexo,
    condutor: papel === "condutor" ? "S" : "N",
    passageiro: papel === "passageiro" ? "S" : "N",
    pedestre: ehPedestre ? "S" : "N",
    especie_veiculo: ehPedestre ? "OUTROS" : dados.especie_veiculo,
    cinto_seguranca: ehPedestre ? "NÃO" : dados.cinto_seguranca,
    embreagues: dados.embreagues,
    periodo_dia: dados.periodo_dia,
  };
}

function extrairMensagemErro(erro, status) {
  if (Array.isArray(erro.detail)) {
    return erro.detail.map((item) => item.msg).join("; ");
  }
  return erro.detail || `Erro HTTP ${status}`;
}

function exibirResultado({ titulo, badge, descricao, tipo }) {
  resultadoEl.className = `resultado ${tipo}`;
  resultadoEl.innerHTML = `
    <div class="resultado-header">
      <span class="resultado-titulo">${titulo}</span>
      ${badge ? `<span class="resultado-badge">${badge}</span>` : ""}
    </div>
    <p class="resultado-desc">${descricao}</p>
  `;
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
      throw new Error(extrairMensagemErro(erro, response.status));
    }

    const data = await response.json();
    const comFerimentos = data.com_ferimentos === 1;

    exibirResultado({
      titulo: comFerimentos
        ? "⚠️ Severidade: Alta tendência de ferimentos"
        : "✅ Severidade: Tendência a não ter ferimentos",
      badge: comFerimentos
        ? "Classe 1 · Com ferimentos"
        : "Classe 0 · Sem ferimentos",
      descricao: data.mensagem,
      tipo: comFerimentos ? "ferimentos" : "sem-ferimentos",
    });
  } catch (err) {
    exibirResultado({
      titulo: "Não foi possível avaliar a ocorrência",
      badge: "Erro",
      descricao: `Verifique se o back-end está rodando em ${API_URL}. (${err.message})`,
      tipo: "erro",
    });
  } finally {
    btnSubmit.disabled = false;
    btnSubmit.textContent = "Avaliar Severidade da Ocorrência";
  }
});

atualizarCamposPorPapel();
