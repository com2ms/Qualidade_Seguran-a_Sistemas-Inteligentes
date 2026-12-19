import os
from typing import Any, Dict, List, Tuple
import joblib
import pandas as pd


class PreditorAcidentes:
    """Encapsula o carregamento do artefato serializado e a inferência do modelo."""

    def __init__(self, caminho_modelo: str):
        self.caminho_modelo = caminho_modelo
        self.modelo, self.colunas_esperadas = self._carregar_artefato()

    def _carregar_artefato(self) -> Tuple[Any, List[str]]:
        if not os.path.exists(self.caminho_modelo):
            raise FileNotFoundError(f"Artefato não encontrado em: {self.caminho_modelo}")

        objeto = joblib.load(self.caminho_modelo)

        if isinstance(objeto, dict):
            modelo = (
                objeto.get("modelo")
                or objeto.get("pipeline")
                or objeto.get("model")
                or objeto.get("estimador")
            )
            colunas = (
                objeto.get("colunas_entrada")
                or objeto.get("colunas")
                or objeto.get("features")
            )
        else:
            modelo = objeto
            colunas = list(getattr(modelo, "feature_names_in_", []))

        if not colunas:
            caminho_x_test = os.path.join(os.path.dirname(self.caminho_modelo), "X_test_acidentes_sp.csv")
            if os.path.exists(caminho_x_test):
                colunas = list(pd.read_csv(caminho_x_test, encoding="utf-8-sig", nrows=1).columns)

        return modelo, colunas

    def prever(self, dados: Dict[str, Any]) -> Dict[str, Any]:
        """Recebe os 10 atributos brutos do formulário, aplica One-Hot Encoding e retorna a predição."""
        registro = {
            "periodo_dia": str(dados["periodo_dia"]).strip(),
            "condicao_metereologica": str(dados["condicao_metereologica"]).strip(),
            "tipo_pista": str(dados["tipo_pista"]).strip(),
            "trecho_via": str(dados["trecho_via"]).strip(),
            "uso_solo": str(dados["uso_solo"]).strip(),
            "tipo_acidente": str(dados["tipo_acidente"]).strip(),
            "tipo_veiculo": str(dados["tipo_veiculo"]).strip(),
            "multiplos_veiculos": int(dados["multiplos_veiculos"]),
            "papel_envolvido": str(dados["papel_envolvido"]).strip(),
            "faixa_etaria_risco": str(dados["faixa_etaria_risco"]).strip(),
        }

        df_entrada = pd.DataFrame([registro])
        X_codificado = pd.get_dummies(df_entrada, drop_first=False, dtype=int)
        X_alinhado = X_codificado.reindex(columns=self.colunas_esperadas, fill_value=0)

        classe = int(self.modelo.predict(X_alinhado)[0])
        descricao = (
            "Vítima (Ferimentos Leves/Graves ou Óbito)"
            if classe == 1
            else "Ileso (Sem Lesões)"
        )

        return {
            "classe_predita": classe,
            "descricao": descricao
        }
