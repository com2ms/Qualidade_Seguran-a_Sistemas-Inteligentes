from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime
from model import Base


class OcorrenciaPredita(Base):
    __tablename__ = "ocorrencias_preditas"

    id = Column(Integer, primary_key=True, autoincrement=True)

    # Contexto ambiental e da via
    periodo_dia = Column(String(30), nullable=False)
    condicao_metereologica = Column(String(50), nullable=False)
    tipo_pista = Column(String(50), nullable=False)
    trecho_via = Column(String(50), nullable=False)
    uso_solo = Column(String(20), nullable=False)

    # Dinâmica do acidente e veículo
    tipo_acidente = Column(String(60), nullable=False)
    tipo_veiculo = Column(String(60), nullable=False)
    multiplos_veiculos = Column(Integer, nullable=False)

    # Perfil do envolvido
    papel_envolvido = Column(String(40), nullable=False)
    faixa_etaria_risco = Column(String(40), nullable=False)

    # Resultado da inferência do modelo de ML (0 = Ileso | 1 = Vítima)
    classe_predita = Column(Integer, nullable=False)
    descricao = Column(String(120), nullable=False)
    data_registro = Column(DateTime, default=datetime.now)

    def to_dict(self):
        return {
            "id": self.id,
            "periodo_dia": self.periodo_dia,
            "condicao_metereologica": self.condicao_metereologica,
            "tipo_pista": self.tipo_pista,
            "trecho_via": self.trecho_via,
            "uso_solo": self.uso_solo,
            "tipo_acidente": self.tipo_acidente,
            "tipo_veiculo": self.tipo_veiculo,
            "multiplos_veiculos": self.multiplos_veiculos,
            "papel_envolvido": self.papel_envolvido,
            "faixa_etaria_risco": self.faixa_etaria_risco,
            "classe_predita": self.classe_predita,
            "descricao": self.descricao,
            "data_registro": self.data_registro.strftime("%d/%m/%Y %H:%M:%S")
        }
