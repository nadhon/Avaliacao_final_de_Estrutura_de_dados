class NoBPlus:
    def __init__(self, folha=True):
        self.chaves = []
        self.filhos = []
        self.folha = folha
        self.prox_folha = None # Só é usado nas folhas

class ArvoreBmais_0318:

    M = 4 # Ordem m = 4, máximo de m-1 = 3 chaves por nó

    def __init__(self):
        self.raiz = NoBPlus(folha=True)
        self.contador_divisoes = 0
    
    def dividir_filho_0318(self, pai, i):
        cheio = pai.filhos[i]
        novo = NoBPlus(folha=cheio.folha)

        if cheio.folha:
            meio = len(cheio.chaves) // 2
            novo.chaves = cheio.chaves[meio:]
            cheio.chaves = cheio.chaves[:meio]
            novo.prox_folha = cheio.prox_folha
            cheio.prox_folha = novo
            chave_subida = novo.chaves[0]
        else:
            meio = len(cheio.chaves) // 2
            chave_subida = cheio.chaves[meio]
            novo.chaves = cheio.chaves[meio +1:]
            cheio.chaves = cheio.chaves[:meio]
            novo.filhos = cheio.filhos[meio +1:]
            cheio.filhos = cheio.filhos[:meio +1]

        pai.chaves.insert(i, chave_subida)
        pai.filhos.insert(i + 1, novo)
        self.contador_divisoes += 1

    def inserir_0318(self, chaves):
        raiz = self.raiz
        if len(raiz.chaves) == self.M -1:
            nova_raiz = NoBPlus(folha=False)
            nova_raiz.filhos.append(raiz)
            self.raiz = nova_raiz
            self.dividir_filho_0318(nova_raiz, 0)
            self.inserir_nao_cheio_0318(nova_raiz, chaves)
        else:
            self.inserir_nao_cheio_0318(raiz, chaves)

    def inserir_nao_cheio_0318(self, no, chave):
        if no.folha:
            no.chaves.append(chave)
            no.chaves.sort()
            return

        i = 0
        while i < len(no.chaves) and chave >= no.chaves[i]:
            i += 1

        if len(no.filhos[i].chaves) == self.M -1:
            self.dividir_filho_0318(no, i)
            if chave >= no.chaves[i]:
                i += 1

        self.inserir_nao_cheio_0318(no.filhos[i], chave)

    def buscar_0318(self, chave):
        no = self.raiz
        while not no.folha:
            i = 0
            while i < len(no.chaves) and chave >= no.chaves[i]:
                i += 1
            no = no.filhos[i]
        return chave in no.chaves

    def buscar_intervalo_0318(self, a, b):
        no = self.raiz
        while not no.folha:
            i = 0
            while i < len(no.chaves) and a >= no.chaves[i]:
                i += 1
            no = no.filhos[i]

        resultado = []
        while no is not None:
            for c in no.chaves:
                if c > b:
                    return resultado
                if c >= a:
                    resultado.append(c)
            no = no.prox_folha
        return resultado


b = ArvoreBmais_0318()
for c in [50, 23, 71, 18, 35, 63, 6, 93]:
    b.inserir_0318(c)

print("Divisões:", b.contador_divisoes)
print("Buscar 35", b.buscar_0318(35))
print("Buscar 99", b.buscar_0318(99))
print("Intervalo 20 a 60", b.buscar_intervalo_0318(20, 60))