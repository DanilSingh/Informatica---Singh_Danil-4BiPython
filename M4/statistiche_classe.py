"""Funzioni per l'analisi dei voti di una classe."""


def media(voti: list[float]) -> float:
    """Restituisce la media aritmetica dei voti."""
    return sum(voti) / len(voti)


def insufficienti(voti: list[float], soglia: float = 6.0) -> list[float]:
    """Restituisce i voti inferiori alla soglia indicata."""
    return [v for v in voti if v < soglia]


if __name__ == "__main__":
    prova = [7.5, 5.0, 6.0, 4.5]
    print("prova del modulo:", media(prova), insufficienti(prova))
