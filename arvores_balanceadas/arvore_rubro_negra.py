class NoRN:
    def __init__(self, chave, cor="VERMELHO"):
        self.chave = chave
        self.cor = cor

        self.esquerda = None
        self.direita = None
        self.pai = None

class ArvoreRubroNegra:
    def __init__(self):
        self.folha_vazia = NoRN(None, "PRETO")

        self.folha_vazia.esquerda = self.folha_vazia
        self.folha_vazia.direita = self.folha_vazia
        self.folha_vazia.pai = self.folha_vazia

        self.raiz = self.folha_vazia

    def inserir(self, chave):
        novo = NoRN(chave)
        novo.esquerda = self.folha_vazia
        novo.direita = self.folha_vazia

        pai = self.folha_vazia
        atual = self.raiz

        while atual != self.folha_vazia:
            pai = atual

            if novo.chave < atual.chave:
                atual = atual.esquerda
            else:
                atual = atual.direita
        novo.pai = pai

        if pai == self.folha_vazia:
            self.raiz = novo
        elif novo.chave < pai.chave:
            pai.esquerda = novo
        else:
            pai.direita = novo


    def rotacao_direita(self, x):
        y = x.esquerda

        x.esquerda = y.direita

        if y.direita != self.folha_vazia:
            y.direita.pai = x
        y.pai = x.pai

        if x.pai == self.folha_vazia:
            self.raiz = y
        
        elif x == x.pai.direita:
            x.pai.direita = y 
        else:
            x.pai.esquerda = y

        y.direita = x
        x.pai = y