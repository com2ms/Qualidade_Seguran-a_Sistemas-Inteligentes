from typing import List, Literal
from pydantic import BaseModel, Field


class AcidenteInputSchema(BaseModel):
    """Schema de entrada com as 10 features para predição de risco individual (Ileso vs. Vítima)."""

    periodo_dia: Literal[
        "Pleno dia",
        "Plena Noite",
        "Anoitecer",
        "Amanhecer"
    ] = Field(
        default="Pleno dia",
        description="Fase de luminosidade do dia no momento do acidente."
    )

    condicao_metereologica: Literal[
        "Céu Claro / Sol",
        "Nublado",
        "Chuva / Garoa",
        "Nevoeiro / Neblina",
        "Vento / Granizo",
        "Ignorado"
    ] = Field(
        default="Céu Claro / Sol",
        description="Condição climática predominante no local e horário da ocorrência."
    )

    tipo_pista: Literal[
        "Pista Dupla / Múltipla",
        "Pista Simples"
    ] = Field(
        default="Pista Dupla / Múltipla",
        description="Configuração física da rodovia (pista com canteiro/divisão central ou pista simples)."
    )

    trecho_via: Literal[
        "Trecho Reto",
        "Trecho Curvo",
        "Cruzamento",
        "Outros (Rotatória, Ponte, Túnel)"
    ] = Field(
        default="Trecho Reto",
        description="Geometria ou traçado da via onde ocorreu o sinistro."
    )

    uso_solo: Literal[
        "Urbano",
        "Rural",
        "Não Informado"
    ] = Field(
        default="Urbano",
        description="Característica do entorno da rodovia (perímetro urbano ou zona rural)."
    )

    tipo_acidente: Literal[
        "Colisão Traseira",
        "Colisão Lateral",
        "Colisão Transversal",
        "Colisão Frontal",
        "Engavetamento",
        "Saída de Pista / Choque Objeto",
        "Capotamento / Tombamento",
        "Queda / Atropelamento",
        "Outros (Incêndio, Derramamento, Danos Eventuais)"
    ] = Field(
        default="Colisão Lateral",
        description="Dinâmica principal da ocorrência rodoviária."
    )

    tipo_veiculo: Literal[
        "Automóvel",
        "Camionete / Utilitário",
        "Motocicleta / Motoneta",
        "Caminhão / Carreta",
        "Ônibus / Micro-ônibus",
        "Bicicleta",
        "Pedestre",
        "Veículo Não Informado"
    ] = Field(
        default="Motocicleta / Motoneta",
        description="Categoria do veículo ocupado pelo envolvido (ou 'Pedestre' quando não embarcado)."
    )

    multiplos_veiculos: Literal[0, 1] = Field(
        default=1,
        description="Indicador binário de envolvimento de veículos: 0 = Veículo Único | 1 = Múltiplos Veículos."
    )

    papel_envolvido: Literal[
        "Condutor",
        "Passageiro",
        "Pedestre",
        "Outros (Testemunha, Cavaleiro)"
    ] = Field(
        default="Condutor",
        description="Condição ou função da pessoa envolvida na ocorrência."
    )

    faixa_etaria_risco: Literal[
        "Menor (<18)",
        "Jovem (18-29)",
        "Adulto (30-59)",
        "Idoso (60+)",
        "Não Informada"
    ] = Field(
        default="Jovem (18-29)",
        description="Faixa etária agrupada do indivíduo envolvido."
    )


class PredicaoRespostaSchema(BaseModel):
    """Schema de resposta com a classe predita pelo modelo de Machine Learning."""
    id: int = Field(..., description="ID do registro salvo no banco de dados", examples=[1])
    mensagem: str = Field(..., examples=["Predição realizada e salva com sucesso!"])
    classe_predita: int = Field(..., description="0 = Ileso | 1 = Vítima", examples=[1])
    descricao: str = Field(..., examples=["Vítima (Ferimentos Leves/Graves ou Óbito)"])


class OcorrenciaItemSchema(AcidenteInputSchema):
    """Schema que representa um registro completo recuperado do histórico SQLite."""
    id: int = Field(..., examples=[1])
    classe_predita: int = Field(..., examples=[1])
    descricao: str = Field(..., examples=["Vítima (Ferimentos Leves/Graves ou Óbito)"])
    data_registro: str = Field(..., examples=["05/12/2026 12:15:30"])


class ListaHistoricoRespostaSchema(BaseModel):
    """Schema de resposta para a listagem do histórico de predições."""
    ocorrencias: List[OcorrenciaItemSchema]


class OcorrenciaIdPath(BaseModel):
    """Schema de parâmetro de rota para identificar um registro pelo ID."""
    id: int = Field(..., description="ID do registro no banco de dados")


class ErroSchema(BaseModel):
    """Schema padrão para retorno de erros."""
    erro: str = Field(..., examples=["Descrição do erro ocorrido."])


class MensagemRespostaSchema(BaseModel):
    """Schema padrão para confirmação de operações como exclusão."""
    mensagem: str = Field(..., examples=["Registro removido com sucesso!"])
