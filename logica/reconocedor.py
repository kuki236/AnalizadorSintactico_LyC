class ReconocedorPDA:
    def __init__(self):
        self.pila = []
        self.log_pasos = [] 

    def validar(self, tokens):
        self.pila = []
        self.log_pasos = []
        self.log_pasos.append(f"INICIO DEL ANÁLISIS: {len(tokens)} tokens detectados.\n")

        for i, token in enumerate(tokens):
            paso = f"[{i+1}] Token: '{token}'".ljust(25)
            
            try:
                if token == "si":
                    self.pila.append("S")
                    paso += " -> ACCIÓN: APILAR (S)"

                elif token == "mientras":
                    self.pila.append("M")
                    paso += " -> ACCIÓN: APILAR (M)"

                elif token == "sino":
                    if not self.pila or self.pila[-1] != "S":
                        self.log_pasos.append(paso + " -> ERROR: 'sino' sin 'si'.")
                        return False, self.log_pasos, "Error de Sintaxis en 'sino'"
                    paso += " -> VERIFICACIÓN: OK (Dentro de SI)"

                elif token == "finsi":
                    if not self.pila or self.pila[-1] != "S":
                        self.log_pasos.append(paso + " -> ERROR: Cierre inesperado.")
                        return False, self.log_pasos, "Error: 'finsi' no coincide."
                    self.pila.pop()
                    paso += " -> ACCIÓN: DESAPILAR (S)"

                elif token == "finmientras":
                    if not self.pila or self.pila[-1] != "M":
                        self.log_pasos.append(paso + " -> ERROR: Cierre inesperado.")
                        return False, self.log_pasos, "Error: 'finmientras' no coincide."
                    self.pila.pop()
                    paso += " -> ACCIÓN: DESAPILAR (M)"
                
                self.log_pasos.append(paso + f" | Pila: {self.pila}")

            except Exception as e:
                return False, self.log_pasos, str(e)

        if len(self.pila) == 0:
            self.log_pasos.append("\n>>> ANÁLISIS FINALIZADO: Pila vacía.")
            return True, self.log_pasos, "CADENA ACEPTADA"
        else:
            self.log_pasos.append(f"\n>>> ERROR FINAL: Pila no vacía: {self.pila}")
            return False, self.log_pasos, "Error: Estructuras sin cerrar."