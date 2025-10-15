from A_bileta import Bilete

def totali(bileta: list[Bilete]) -> float:
    return sum(b.price() for b in bileta)

def raport_per_origjine(bileta: list[Bilete], origj: str) -> int:
    return sum(1 for b in bileta if b.origjin == origj)

def fatura_detajuar(bileta: list[Bilete]) -> str:
    rreshta = []
    for b in bileta:
        rreshta.append(f"{b} | Çmim: {b.price():.2f} L")
    return "\n".join(rreshta)
