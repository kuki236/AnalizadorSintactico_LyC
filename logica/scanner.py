class Scanner:
    def __init__(self):
        self.tokens_validos = ["si", "sino", "finsi", "mientras", "finmientras"]

    def obtener_tokens(self, codigo_fuente):
        codigo_limpio = codigo_fuente.replace('\n', ' ').replace('\t', ' ')
        
        palabras = codigo_limpio.split(' ')
        tokens = []

        for p in palabras:
            token = p.strip().lower()
            if token in self.tokens_validos:
                tokens.append(token)
            elif token == "":
                continue
            
        return tokens