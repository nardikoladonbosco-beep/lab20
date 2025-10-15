from B_llojete_biletave import BileteUrbane, BileteNderqytet, AbonimStudent
from C_raporte import totali, raport_per_origjine, fatura_detajuar


bileta = [
    BileteUrbane("Tiranë", "Tiranë", 100.0, zona=1),
    BileteUrbane("Tiranë", "Tiranë", 100.0, zona=3),
    BileteNderqytet("Tiranë", "Durrës", 200.0, km=40, tarife_per_km=2.0),
    BileteNderqytet("Elbasan", "Shkodër", 250.0, km=150, tarife_per_km=2.5),
    AbonimStudent("Tiranë", "Tiranë", 150.0, zbritje=0),
    AbonimStudent("Durrës", "Tiranë", 150.0, zbritje=50)
]


print("🧾 Faturë përmbledhëse")
print(f"Totali i të ardhurave: {totali(bileta):.2f} L")
print(f"Bileta nga Tiranë: {raport_per_origjine(bileta, 'Tiranë')}")
print("\nDetaje:")
print(fatura_detajuar(bileta))
