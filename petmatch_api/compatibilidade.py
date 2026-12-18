"""Calcula o quanto um pet combina com o perfil de um adotante.

A nota vai de 0 a 100 e soma três critérios:
- 40 pontos se o pet convive com crianças, ou se o adotante não tem crianças
- 30 pontos se o pet convive com outros pets, ou se o adotante não tem pets
- 30 pontos se a energia do pet é igual ao nível de atividade do adotante,
  15 se a diferença é de um nível e 0 se é de dois
"""

NIVEIS = {
    "Baixo": 1,
    "Baixa": 1,
    "Medio": 2,
    "Médio": 2,
    "Media": 2,
    "Média": 2,
    "Alto": 3,
    "Alta": 3,
}


def _nivel(valor):
    if not valor:
        return 2
    return NIVEIS.get(str(valor).strip(), 2)


def calcular_compatibilidade(pet, adotante):
    """Retorna a nota de compatibilidade entre um pet e um adotante."""
    pontos = 0

    if not adotante.temCriancas or pet.aceitaCriancas:
        pontos += 40

    if not adotante.temPets or pet.aceitaPets:
        pontos += 30

    distancia = abs(_nivel(pet.energia) - _nivel(adotante.nivelAtividade))
    if distancia == 0:
        pontos += 30
    elif distancia == 1:
        pontos += 15

    return pontos


def ordenar_por_compatibilidade(pets, adotante):
    """Devolve pares (nota, pet) da maior compatibilidade para a menor."""
    avaliados = [(calcular_compatibilidade(pet, adotante), pet) for pet in pets]
    avaliados.sort(key=lambda item: (-item[0], item[1].nome or ""))
    return avaliados
