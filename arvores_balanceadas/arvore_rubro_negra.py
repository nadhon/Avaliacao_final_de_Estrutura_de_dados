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
        self.contador_rotacoes = 0

    def inserir_rb_0318(self, chave):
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
        self.inserir_fixup_0318(novo)


    def rotacao_direita_0318(self, x):
        self.contador_rotacoes += 1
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

    def rotacao_esquerda_0318(self, y):
        self.contador_rotacoes += 1
        x = y.direita

        y.direita = x.esquerda

        if x.esquerda != self.folha_vazia:
            x.esquerda.pai = y
        x.pai = y.pai

        if y.pai == self.folha_vazia:
            self.raiz = x
        
        elif y == y.pai.esquerda:
            y.pai.esquerda = x
        else:
            y.pai.direita = x

        x.esquerda = y
        y.pai = x

    def inserir_fixup_0318(self, z):
        while z.pai.cor == "VERMELHO":
            if z.pai == z.pai.pai.esquerda:
                tio = z.pai.pai.direita
                if tio.cor == "VERMELHO":
                    z.pai.cor = "PRETO"
                    tio.cor = "PRETO"
                    z.pai.pai.cor = "VERMELHO"
                    z = z.pai.pai
                else:
                    if z == z.pai.direita:
                        z = z.pai
                        self.rotacao_esquerda_0318(z)
                    z.pai.cor = "PRETO"
                    z.pai.pai.cor = "VERMELHO"
                    self.rotacao_direita_0318(z.pai.pai)
            else:
                tio = z.pai.pai.esquerda
                if tio.cor == "VERMELHO":
                    z.pai.cor = "PRETO"
                    tio.cor = "PRETO"
                    z.pai.pai.cor = "VERMELHO"
                    z = z.pai.pai
                else:
                    if z == z.pai.esquerda:
                        z = z.pai
                        self.rotacao_direita_0318(z)
                    z.pai.cor = "PRETO"
                    z.pai.pai.cor = "VERMELHO"
                    self.rotacao_esquerda_0318(z.pai.pai)
        self.raiz.cor = "PRETO"

    def remover_fixup_0318(self, x):
        while x != self.raiz and x.cor == "PRETO":
            if x == x.pai.esquerda:
                w = x.pai.direita
                if w.cor == "VERMELHO":
                    w.cor = "PRETO"
                    x.pai.cor = "VERMELHO"
                    self.rotacao_esquerda_0318(x.pai)
                    w = x.pai.direita
                if w.esquerda.cor == "PRETO" and w.direita.cor == "PRETO":
                    w.cor = "VERMELHO"
                    x = x.pai
                else:
                    if w.direita.cor == "PRETO":
                        w.esquerda.cor = "PRETO"
                        w.cor = "VERMELHO"
                        self.rotacao_direita_0318(w)
                        w = x.pai.direita
                    w.cor = x.pai.cor
                    x.pai.cor = "PRETO"
                    w.direita.cor = "PRETO"
                    self.rotacao_esquerda_0318(x.pai)
                    x = self.raiz
            else:
                w = x.pai.esquerda
                if w.cor == "VERMELHO":
                    w.cor = "PRETO"
                    x.pai.cor = "VERMELHO"
                    self.rotacao_direita_0318(x.pai)
                    w = x.pai.esquerda
                if w.direita.cor == "PRETO" and w.esquerda.cor == "PRETO":
                    w.cor = "VERMELHO"
                    x = x.pai
                else:
                    if w.esquerda.cor == "PRETO":
                        w.direita.cor = "PRETO"
                        w.cor = "VERMELHO"
                        self.rotacao_esquerda_0318(w)
                        w = x.pai.esquerda
                    w.cor = x.pai.cor
                    x.pai.cor = "PRETO"
                    w.esquerda.cor = "PRETO"
                    self.rotacao_direita_0318(x.pai)
                    x = self.raiz
        x.cor = "PRETO"
    def buscar_0318(self, chave):
        atual = self.raiz
        while atual != self.folha_vazia and atual.chave != chave:
            if chave < atual.chave:
                atual = atual.esquerda
            else:
                atual = atual.direita
        return atual

    def transplante_0318(self, u, v):
        if u.pai == self.folha_vazia:
            self.raiz = v
        elif u == u.pai.esquerda:
            u.pai.esquerda = v
        else:
            u.pai.direita = v
        v.pai = u.pai

    def minimo_0318(self, no):
        while no.esquerda != self.folha_vazia:
            no = no.esquerda
        return no

    def remover_rb_0318(self, chave):
        z = self.buscar_0318(chave)
        if z == self.folha_vazia:
            return

        y = z
        cor_y_original = y.cor

        if z.esquerda == self.folha_vazia:
            x = z.direita
            self.transplante_0318(z, z.direita)
        elif z.direita == self.folha_vazia:
            x = z.esquerda
            self.transplante_0318(z, z.esquerda)
        else:
            y = self.minimo_0318(z.direita)
            cor_y_original = y.cor
            x = y.direita
            if y.pai == z:
                x.pai = y
            else:
                self.transplante_0318(y, y.direita)
                y.direita = z.direita
                y.direita.pai = y
            self.transplante_0318(z, y)
            y.esquerda = z.esquerda
            y.esquerda.pai = y
            y.cor = z.cor

        if cor_y_original == "PRETO":
            self.remover_fixup_0318(x)

        self.folha_vazia.pai = self.folha_vazia

    def verificar_invariantes(self):
        # Proriedade 1: a raiz é preta
        if self.raiz.cor != "PRETO":
            return False

        def verificar_no(no):
            if no == self.folha_vazia:
                return 1 # Cada folha vazia é preta, então retorna 1 para contar o número de nós pretos no caminho até a folha.
            if no.cor == "VERMELHO":
                if no.pai.cor == "VERMELHO":
                    return -1 # Dois nós vermelhos consecutivos violam a propriedade da árvore rubro-negra.
            altura_esq = verificar_no(no.esquerda)
            altura_dir = verificar_no(no.direita)

            # Propriedade 5: todos os caminhos de um nó até suas folhas descendentes contêm o mesmo número de nós pretos.
            if altura_esq == -1 or altura_dir == -1 or altura_esq != altura_dir:
                return -1 # Retorna -1 para indicar que a propriedade 5 foi violada.
            return altura_esq + (1 if no.cor == "PRETO" else 0) # Retorna o número de nós pretos no caminho até a folha.
        return verificar_no(self.raiz) != -1
    
    def listar_0318(self):
        resultado = []
        def percorrer(no):
            if no == self.folha_vazia:
                return
            percorrer(no.esquerda)
            resultado.append((no.chave, no.cor))
        percorrer(self.raiz)
        return resultado

arv = ArvoreRubroNegra()
for c in [10, 20, 30]:
    arv.inserir_rb_0318(c)
print("Arvore rubro negra", arv.listar_0318())
print("Rotações:", arv.contador_rotacoes)
print("Válida:", arv.verificar_invariantes())