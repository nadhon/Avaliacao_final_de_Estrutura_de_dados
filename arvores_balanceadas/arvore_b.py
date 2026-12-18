class NoB:
    def __init__(self, folha=True):
        self.chaves = []
        self.filhos = []
        self.folha = folha

class ArvoreB_0318:

    T = 3 # grau mínimo, máximo de 2T-1 = 5 chaves por nó

    def __init__(self):
        self.raiz = NoB(folha=True)
        self.contador_divisoes = 0

    def dividir_filho_b_0318(self, pai, i):
        t = self.T
        cheio = pai.filhos[i]
        novo = NoB(folha=cheio.folha)

        mediana = cheio.chaves[t - 1]
        novo.chaves = cheio.chaves[t:]
        cheio.chaves = cheio.chaves[:t - 1]

        if not cheio.folha:
            novo.filhos = cheio.filhos[t:]
            cheio.filhos = cheio.filhos[:t]

        pai.filhos.insert(i + 1, novo)
        pai.chaves.insert(i, mediana)
        self.contador_divisoes += 1

    def inserir_b_0318(self, chave):
        raiz = self.raiz
        if len(raiz.chaves) == (2 * self.T - 1):
            # raiz cheia, cria novas raizes e divide a antiga
            nova_raiz = NoB(folha=False)
            nova_raiz.filhos.append(raiz)
            self.raiz = nova_raiz
            self.dividir_filho_b_0318(nova_raiz, 0)
            self.inserir_nao_cheio_b_0318(nova_raiz, chave)
        else:
            self.inserir_nao_cheio_b_0318(raiz, chave)

    def inserir_nao_cheio_b_0318(self, no, chave):
        if no.folha:
            # insere a chave no nó folha
            no.chaves.append(chave)
            no.chaves.sort()
            return
        i = 0

        while i < len(no.chaves) and chave > no.chaves[i]:
            i += 1

        if len(no.filhos[i].chaves) == (2 * self.T - 1):
            self.dividir_filho_b_0318(no, i)
            if chave > no.chaves[i]:
                i += 1

        self.inserir_nao_cheio_b_0318(no.filhos[i], chave)

    def busca_b_0318(self, chave, no=None):
        if no is None:
            no = self.raiz
        i = 0
        while i < len(no.chaves) and chave > no.chaves[i]:
            i += 1
        if i < len(no.chaves) and chave == no.chaves[i]:
            return True
        if no.folha:
            return False
        return self.busca_b_0318(chave, no.filhos[i])

    def percurso_em_ordem_0318(self, no=None, resultado=None):
        if no is None:
            no = self.raiz
        if resultado is None:
            resultado = []
        for i, chave in enumerate(no.chaves):
            if not no.folha:
                self.percurso_em_ordem_0318(no.filhos[i], resultado)
            resultado.append(chave)
        if not no.folha:
            self.percurso_em_ordem_0318(no.filhos[-1], resultado)
        return resultado

b = ArvoreB_0318()
for c in [50, 23, 71, 18, 35, 63, 6, 93]:
    b.inserir_b_0318(c)

print("Divisões", b.contador_divisoes)
print("Em ordem:", b.percurso_em_ordem_0318())
print("Buscar 35:", b.busca_b_0318(35))
print("Buscar 99", b.busca_b_0318(99))