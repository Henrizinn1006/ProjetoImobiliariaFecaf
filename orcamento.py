class OrcamentoAluguel:
    def __init__(self, tipo, quartos, garagem, vagas_estudio, tem_criancas):
        self.tipo = tipo
        self.quartos = int(quartos)
        self.garagem = garagem
        self.vagas_estudio = int(vagas_estudio)
        self.tem_criancas = tem_criancas
        self.valor_contrato = 2000
        self.valor_final = 0

    def calcular(self):
        if self.tipo == "Apartamento":
            valor = 700
            if self.quartos == 2:
                valor += 200
            if not self.tem_criancas:
                valor *= 0.95

        elif self.tipo == "Casa":
            valor = 900
            if self.quartos == 2:
                valor += 250

        elif self.tipo == "Estúdio":
            valor = 1200
            if self.vagas_estudio >= 2:
                valor += 250
                if self.vagas_estudio > 2:
                    valor += (self.vagas_estudio - 2) * 60
        else:
            valor = 0

        if self.tipo in ["Apartamento", "Casa"] and self.garagem:
            valor += 300

        self.valor_final = round(valor, 2)
        return self.valor_final

    def gerar_parcelas(self):
        return [(i, self.valor_final) for i in range(1, 13)]
