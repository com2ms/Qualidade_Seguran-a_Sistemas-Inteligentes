const API_BASE = "http://127.0.0.1:5000";
const LIMITE_INICIAL = 5;

let historicoCompleto = [];
let historicoExpandido = false;

// Suporte adicional de clique/toque para o pop-up "Sobre o Projeto" (além do hover CSS)
const btnNavSobre = document.getElementById("btn-nav-sobre");
const popoverSobre = document.getElementById("popover-sobre");

if (btnNavSobre && popoverSobre) {
  btnNavSobre.addEventListener("click", (event) => {
    event.stopPropagation();
    const aberto = popoverSobre.classList.toggle("visivel");
    btnNavSobre.classList.toggle("ativo", aberto);
    btnNavSobre.setAttribute("aria-expanded", String(aberto));
  });

  document.addEventListener("click", (event) => {
    if (!popoverSobre.contains(event.target) && event.target !== btnNavSobre) {
      popoverSobre.classList.remove("visivel");
      btnNavSobre.classList.remove("ativo");
      btnNavSobre.setAttribute("aria-expanded", "false");
    }
  });
}

function formatarVeiculoPapel(item) {
  if (item.tipo_veiculo === "Pedestre") {
    return "Pedestre / Pedestre";
  }
  return `${item.tipo_veiculo} / ${item.papel_envolvido}`;
}

function renderizarTabelaHistorico() {
  const tbody = document.getElementById("corpo-historico");
  const controleExpansao = document.getElementById("controle-expansao");
  const btnExpandir = document.getElementById("btn-expandir-historico");

  if (!tbody) return;

  if (!historicoCompleto || historicoCompleto.length === 0) {
    tbody.innerHTML = '<tr><td colspan="6" class="texto-centro">Nenhuma predição registrada ainda.</td></tr>';
    if (controleExpansao) controleExpansao.classList.add("oculto");
    return;
  }

  const registrosVisiveis = historicoExpandido
    ? historicoCompleto
    : historicoCompleto.slice(0, LIMITE_INICIAL);

  tbody.innerHTML = registrosVisiveis.map((item) => `
    <tr>
      <td>#${item.id}</td>
      <td>${item.tipo_acidente} / ${item.uso_solo}</td>
      <td>${formatarVeiculoPapel(item)}</td>
      <td>${item.faixa_etaria_risco}</td>
      <td><strong>${item.classe_predita === 1 ? "Vítima (lesões leves/graves/óbito)" : "Ileso (sem lesões)"}</strong></td>
      <td>
        <button type="button" class="btn-excluir" onclick="excluirRegistro(${item.id})">Excluir</button>
      </td>
    </tr>
  `).join("");

  if (controleExpansao && btnExpandir) {
    if (historicoCompleto.length > LIMITE_INICIAL) {
      controleExpansao.classList.remove("oculto");
      btnExpandir.textContent = historicoExpandido
        ? `Recolher (mostrar últimos ${LIMITE_INICIAL})`
        : `Ver todos os registros (${historicoCompleto.length})`;
    } else {
      controleExpansao.classList.add("oculto");
    }
  }
}

async function carregarHistorico() {
  const tbody = document.getElementById("corpo-historico");
  try {
    const response = await fetch(`${API_BASE}/historico`);
    const data = await response.json();
    historicoCompleto = data.ocorrencias || [];
    renderizarTabelaHistorico();
  } catch (error) {
    if (tbody) {
      tbody.innerHTML = '<tr><td colspan="6" class="texto-centro">Erro ao carregar histórico.</td></tr>';
    }
  }
}

async function excluirRegistro(id) {
  try {
    const response = await fetch(`${API_BASE}/del_historico/${id}`, { method: "DELETE" });
    if (response.ok) {
      await carregarHistorico();
    }
  } catch (error) {
    alert("Não foi possível excluir o registro.");
  }
}

function exibirResultado(texto, ehVitima) {
  const resultadoBox = document.getElementById("resultado-box");
  const resultadoClasse = document.getElementById("resultado-classe");
  const btnFechar = document.getElementById("btn-fechar-resultado");

  if (!resultadoBox || !resultadoClasse) return;

  resultadoBox.classList.remove("oculto");
  resultadoBox.classList.toggle("vitima", Boolean(ehVitima));
  resultadoClasse.textContent = texto;

  if (btnFechar) {
    requestAnimationFrame(() => btnFechar.focus());
  }
}

function fecharResultado() {
  const resultadoBox = document.getElementById("resultado-box");
  const btnPrever = document.getElementById("btn-prever");

  if (!resultadoBox) return;

  resultadoBox.classList.add("oculto");
  resultadoBox.classList.remove("vitima");

  if (btnPrever) {
    requestAnimationFrame(() => btnPrever.focus());
  }
}

// Sincroniza automaticamente o papel como "Pedestre" quando o tipo de veículo for "Pedestre"
const selectTipoVeiculo = document.getElementById("tipo_veiculo");
const selectPapelEnvolvido = document.getElementById("papel_envolvido");
if (selectTipoVeiculo && selectPapelEnvolvido) {
  selectTipoVeiculo.addEventListener("change", () => {
    if (selectTipoVeiculo.value === "Pedestre") {
      selectPapelEnvolvido.value = "Pedestre";
    }
  });
}

document.getElementById("form-predicao").addEventListener("submit", async (event) => {
  event.preventDefault();

  const btn = document.getElementById("btn-prever");

  const tipoVeiculo = document.getElementById("tipo_veiculo").value;
  const papelEnvolvido = tipoVeiculo === "Pedestre"
    ? "Pedestre"
    : document.getElementById("papel_envolvido").value;

  const payload = {
    periodo_dia: document.getElementById("periodo_dia").value,
    condicao_metereologica: document.getElementById("condicao_metereologica").value,
    tipo_pista: document.getElementById("tipo_pista").value,
    trecho_via: document.getElementById("trecho_via").value,
    uso_solo: document.getElementById("uso_solo").value,
    tipo_acidente: document.getElementById("tipo_acidente").value,
    tipo_veiculo: tipoVeiculo,
    multiplos_veiculos: Number(document.getElementById("multiplos_veiculos").value),
    papel_envolvido: papelEnvolvido,
    faixa_etaria_risco: document.getElementById("faixa_etaria_risco").value,
  };

  btn.disabled = true;
  btn.textContent = "Processando...";

  try {
    const response = await fetch(`${API_BASE}/predict`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.erro || "Erro ao consultar a API.");
    }

    exibirResultado(data.descricao, data.classe_predita === 1);
    await carregarHistorico();
  } catch (error) {
    exibirResultado(`Erro na Predição: ${error.message}`, true);
  } finally {
    btn.disabled = false;
    btn.textContent = "Realizar Predição";
  }
});

const btnExpandir = document.getElementById("btn-expandir-historico");
if (btnExpandir) {
  btnExpandir.addEventListener("click", () => {
    historicoExpandido = !historicoExpandido;
    renderizarTabelaHistorico();
  });
}

const btnAtualizar = document.getElementById("btn-atualizar-historico");
if (btnAtualizar) {
  btnAtualizar.addEventListener("click", carregarHistorico);
}

const btnFecharResultado = document.getElementById("btn-fechar-resultado");
if (btnFecharResultado) {
  btnFecharResultado.addEventListener("click", fecharResultado);
}

document.addEventListener("keydown", (event) => {
  const resultadoBox = document.getElementById("resultado-box");
  const modalAberto = resultadoBox && !resultadoBox.classList.contains("oculto");

  if (!modalAberto) return;

  if (event.key === "Escape") {
    event.preventDefault();
    fecharResultado();
  } else if (
    event.key === "Enter" &&
    document.activeElement !== document.getElementById("btn-fechar-resultado")
  ) {
    event.preventDefault();
    fecharResultado();
  }
});

document.addEventListener("DOMContentLoaded", carregarHistorico);