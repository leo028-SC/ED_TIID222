class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.derecho = None
        self.izquierdo = None

def pedir_numero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Escribe un número entero válido.")

def pedir_si_no(mensaje):
    while True:
        r = input(mensaje + " (s/n): ").strip().lower()
        if r in ("s", "n"):
            return r == "s"
        print("Responde 's' o 'n'.")

def construir_arbol(nodo):
    # Lado izquierdo
    if pedir_si_no(f"¿El nodo {nodo.valor} tiene hijo IZQUIERDO?"):
        valor = pedir_numero(f"  ¿Qué número tendrá el hijo izquierdo de {nodo.valor}? ")
        nodo.izquierdo = Nodo(valor)
        construir_arbol(nodo.izquierdo)

    # Lado derecho
    if pedir_si_no(f"¿El nodo {nodo.valor} tiene hijo DERECHO?"):
        valor = pedir_numero(f"  ¿Qué número tendrá el hijo derecho de {nodo.valor}? ")
        nodo.derecho = Nodo(valor)
        construir_arbol(nodo.derecho)

def imprimir_arbol(nodo, nivel=0, prefijo="Raiz: "):
    if nodo is not None:
        print("  " * nivel + prefijo + str(nodo.valor))
        imprimir_arbol(nodo.izquierdo, nivel + 1, "Izquierdo: ")
        imprimir_arbol(nodo.derecho, nivel + 1, "Derecho: ")

# Programa principal
valor_raiz = pedir_numero("¿Qué número tendrá la raíz? ")
raiz = Nodo(valor_raiz)
construir_arbol(raiz)

print("\nÁrbol final:")
imprimir_arbol(raiz)