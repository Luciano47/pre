"""Pré-processamento de texto (Python) — preparação para ciência de dados.

Limpa um texto: minúsculas, sem acentos, sem pontuação, sem stopwords
(palavras vazias como "de", "a", "o") e conta a frequência das palavras.
"""
import re
import sys
import unicodedata
from collections import Counter

STOPWORDS = {
    "a", "o", "e", "de", "do", "da", "dos", "das", "em", "no", "na",
    "nos", "nas", "um", "uma", "para", "por", "com", "que", "se", "ao",
    "aos", "as", "os", "é", "são", "foi", "ser", "como", "mais", "muito",
}


def remover_acentos(texto: str) -> str:
    normalizado = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in normalizado if not unicodedata.combining(c))


def limpar(texto: str) -> list[str]:
    """Retorna a lista de palavras úteis do texto, já limpas."""
    texto = remover_acentos(texto.lower())
    palavras = re.findall(r"[a-z0-9]+", texto)  # tira pontuação
    return [p for p in palavras if p not in STOPWORDS and len(p) > 2]


def frequencia(texto: str) -> Counter:
    return Counter(limpar(texto))


def mais_comuns(texto: str, n: int = 5) -> list[tuple[str, int]]:
    return frequencia(texto).most_common(n)


def demo() -> None:
    texto = (
        "A segurança de dados protege os dados da empresa. "
        "Com ciência de dados, analisamos os dados e detectamos ataques. "
        "Segurança e dados andam juntos!"
    )
    print("Texto original:")
    print(" ", texto)
    print("\nPalavras limpas:", limpar(texto))
    print("\nMais comuns:")
    for palavra, vezes in mais_comuns(texto):
        print(f"  {palavra}: {'█' * vezes} ({vezes})")


def teste() -> None:
    assert limpar("Olá, Mundo!") == ["ola", "mundo"]
    assert limpar("o gato e o cachorro") == ["gato", "cachorro"]
    assert frequencia("dados dados segurança")["dados"] == 2
    assert mais_comuns("python python java")[0] == ("python", 2)
    assert limpar("") == []
    print("OK - pre_processamento.py: todos os testes passaram")


if __name__ == "__main__":
    if "--teste" in sys.argv:
        teste()
    else:
        demo()
