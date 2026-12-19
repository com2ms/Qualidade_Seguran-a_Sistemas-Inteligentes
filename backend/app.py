import os
from flask import redirect
from flask_cors import CORS
from flask_openapi3 import Info, OpenAPI, Tag

from model import Session, OcorrenciaPredita
from predicao.preditor import PreditorAcidentes
from schemas.acidente import (
    AcidenteInputSchema,
    PredicaoRespostaSchema,
    ListaHistoricoRespostaSchema,
    OcorrenciaIdPath,
    ErroSchema,
)


info = Info(
    title="API de Predição de Risco de Acidentes Rodoviários",
    version="1.0.0",
    description="API para inferência de risco de lesão individual (Ileso vs. Vítima) e gerenciamento de histórico."
)

app = OpenAPI(
    __name__,
    info=info,
    doc_ui=True,
    oauth_config=None
)

CORS(app)

# Carregamento do modelo vencedor
CAMINHO_MODELO = os.path.join(
    os.path.dirname(__file__),
    "ml_arquivos",
    "modelo_svm_acidentes_sp.pkl" #modelo vencedor usado no ambiente de produção. Altere o modelo caso haja um com melhor acurácia.
)
preditor = PreditorAcidentes(CAMINHO_MODELO)


# Definição das Tags
home_tag = Tag(name="Home", description="Redirecionamento para documentação OpenAPI/Swagger")
predicao_tag = Tag(
    name="Predição",
    description="Inferência de risco de lesão individual (Ileso vs. Vítima) e persistência"
)


# Home - Redirecionamento para OpenAPI/Swagger
@app.get('/', tags=[home_tag])
def home():
    """
    Redirecionamento para /openapi.
    """
    return redirect('/openapi')


# Operação de predição (Machine Learning + Banco de Dados)
@app.post(
    '/predict',
    tags=[predicao_tag],
    responses={"200": PredicaoRespostaSchema, "400": ErroSchema, "500": ErroSchema}
)
def predict(body: AcidenteInputSchema):
    """
    Realiza a predição (Ileso = 0 | Vítima = 1) a partir das
    características do sinistro, do veículo e do indivíduo envolvido,
    salvando o resultado no banco SQLite.
    """
    session = Session()
    try:
        dados = body.model_dump()
        resultado = preditor.prever(dados)

        registro_db = OcorrenciaPredita(
            **dados,
            classe_predita=resultado["classe_predita"],
            descricao=resultado["descricao"]
        )
        session.add(registro_db)
        session.commit()

        return {
            "id": registro_db.id,
            "mensagem": "Predição realizada e salva com sucesso!",
            "classe_predita": resultado["classe_predita"],
            "descricao": resultado["descricao"]
        }, 200

    except ValueError as erro_validacao:
        session.rollback()
        return {"erro": str(erro_validacao)}, 400

    except Exception as e:
        session.rollback()
        return {"erro": f"Falha ao processar predição: {str(e)}"}, 500

    finally:
        session.close()


# Listagem do Histórico de Predições
@app.get(
    '/historico',
    tags=[predicao_tag],
    responses={"200": ListaHistoricoRespostaSchema, "500": ErroSchema}
)
def get_historico():
    """
    Retorna todas as predições realizadas e armazenadas no banco SQLite.
    """
    session = Session()
    try:
        registros = session.query(OcorrenciaPredita).order_by(OcorrenciaPredita.id.desc()).all()
        return {"ocorrencias": [r.to_dict() for r in registros]}, 200
    finally:
        session.close()


# Exclusão de Registro do Histórico
@app.delete(
    '/del_historico/<int:id>',
    tags=[predicao_tag],
    responses={"200": PredicaoRespostaSchema, "404": ErroSchema}
)
def del_historico(path: OcorrenciaIdPath):
    """
    Remove uma predição do histórico pelo seu ID.
    """
    session = Session()
    try:
        registro = session.query(OcorrenciaPredita).filter(OcorrenciaPredita.id == path.id).first()
        if not registro:
            return {"erro": "Registro não encontrado."}, 404

        session.delete(registro)
        session.commit()
        return {"mensagem": "Registro removido com sucesso!"}, 200
    finally:
        session.close()


# Inicialização do Servidor em Modo Debug
if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
