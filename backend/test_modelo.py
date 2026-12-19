import os
import pytest
import pandas as pd
from sklearn.metrics import accuracy_score
from predicao.preditor import PreditorAcidentes

"""Limite arbitrado para Pytest."""
THRESHOLD_ACURACIA_MINIMA = 0.77  

DIRETORIO_ARTEFATOS = os.path.join(os.path.dirname(__file__), "ml_arquivos")
CAMINHO_X_TEST = os.path.join(DIRETORIO_ARTEFATOS, "X_test_acidentes_sp.csv")
CAMINHO_Y_TEST = os.path.join(DIRETORIO_ARTEFATOS, "y_test_acidentes_sp.csv")


def _descobrir_modelos_pkl() -> list[str]:
    """Busca os arquivos .pkl em ml_arquivos e lança erro se nenhum for encontrado."""
    if not os.path.exists(DIRETORIO_ARTEFATOS):
        raise RuntimeError(f"Diretório de artefatos não encontrado: {DIRETORIO_ARTEFATOS}")

    arquivos_pkl = sorted(
        arquivo for arquivo in os.listdir(DIRETORIO_ARTEFATOS)
        if arquivo.endswith(".pkl")
    )

    if not arquivos_pkl:
        raise RuntimeError(f"Nenhum arquivo .pkl encontrado em: {DIRETORIO_ARTEFATOS}")

    return arquivos_pkl


ARQUIVOS_PKL = _descobrir_modelos_pkl()


def _avaliar_artefato(nome_arquivo: str) -> float:
    """Carrega o artefato do modelo e calcula a acurácia no conjunto de teste."""
    caminho_modelo = os.path.join(DIRETORIO_ARTEFATOS, nome_arquivo)
    assert os.path.exists(caminho_modelo), f"Artefato ausente: {caminho_modelo}"
    assert os.path.exists(CAMINHO_X_TEST), "Arquivo X_test_acidentes_sp.csv ausente."
    assert os.path.exists(CAMINHO_Y_TEST), "Arquivo y_test_acidentes_sp.csv ausente."

    preditor = PreditorAcidentes(caminho_modelo)
    X_test = pd.read_csv(CAMINHO_X_TEST, encoding="utf-8-sig")
    y_test = pd.read_csv(CAMINHO_Y_TEST, encoding="utf-8-sig").squeeze("columns")

    X_test_alinhado = X_test.reindex(columns=preditor.colunas_esperadas, fill_value=0)
    y_pred = preditor.modelo.predict(X_test_alinhado)
    return accuracy_score(y_test, y_pred)


@pytest.mark.parametrize("arquivo_pkl", ARQUIVOS_PKL, ids=ARQUIVOS_PKL)
def test_desempenho_modelos_notebook(arquivo_pkl: str, capsys):
    """Valida a acurácia de cada arquivo .pkl encontrado contra o threshold mínimo."""
    acuracia = _avaliar_artefato(arquivo_pkl)

    with capsys.disabled():
        print(f" -> Acurácia: {acuracia:.4f} (mínimo: {THRESHOLD_ACURACIA_MINIMA:.4f})")

    assert acuracia >= THRESHOLD_ACURACIA_MINIMA, (
        f"Modelo '{arquivo_pkl}' reprovado: acurácia ({acuracia:.4f}) abaixo do mínimo ({THRESHOLD_ACURACIA_MINIMA:.4f})."
    )


if __name__ == "__main__":
    import sys
    sys.exit(pytest.main(["-v", __file__]))
