import tkinter as tk
from tkinter import font
from logica.scanner import Scanner
from logica.reconocedor import ReconocedorPDA

class AplicacionGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Reconocedor de Autómata a Pila - Grupo X")
        
        self.scanner = Scanner()
        self.pda = ReconocedorPDA()

        self.root.columnconfigure(0, weight=1) 
        self.root.columnconfigure(1, weight=1)
        self.root.rowconfigure(1, weight=1)   

        lbl_titulo = tk.Label(root, text="ANALIZADOR SINTÁCTICO PDA", font=("Arial", 16, "bold"), bg="#333", fg="white", pady=10)
        lbl_titulo.grid(row=0, column=0, columnspan=2, sticky="ew")

        frame_izq = tk.Frame(root, bg="#f0f0f0", padx=10, pady=10)
        frame_izq.grid(row=1, column=0, sticky="nsew")

        tk.Label(frame_izq, text="CÓDIGO FUENTE:", font=("Arial", 10, "bold"), bg="#f0f0f0").pack(anchor="w")
        
        self.txt_entrada = tk.Text(frame_izq, font=("Consolas", 11), height=20)
        self.txt_entrada.pack(fill="both", expand=True, pady=5)
        self.txt_entrada.insert("1.0", "si\n   mientras\n   finmientras\nfinsi") 

        self.btn_analizar = tk.Button(frame_izq, text="▶ ANALIZAR CÓDIGO", font=("Arial", 12, "bold"), 
                                      bg="#007acc", fg="white", command=self.ejecutar_analisis, cursor="hand2")
        self.btn_analizar.pack(fill="x", pady=10)

        frame_der = tk.Frame(root, bg="#1e1e1e", padx=10, pady=10)
        frame_der.grid(row=1, column=1, sticky="nsew")

        tk.Label(frame_der, text="RESULTADO DEL ANÁLISIS:", font=("Arial", 10, "bold"), bg="#1e1e1e", fg="white").pack(anchor="w")

        self.txt_log = tk.Text(frame_der, font=("Consolas", 10), bg="#2d2d2d", fg="#00ff00", state="disabled")
        self.txt_log.pack(fill="both", expand=True, pady=5)

        self.lbl_estado = tk.Label(frame_der, text="ESPERANDO...", font=("Arial", 14, "bold"), bg="#444", fg="white", pady=5)
        self.lbl_estado.pack(fill="x")

    def ejecutar_analisis(self):
        codigo = self.txt_entrada.get("1.0", tk.END)
        
        tokens = self.scanner.obtener_tokens(codigo)
        
        es_valido, lista_logs, mensaje_final = self.pda.validar(tokens)

        self.txt_log.config(state="normal")
        self.txt_log.delete("1.0", tk.END) 
        
        for linea in lista_logs:
            self.txt_log.insert(tk.END, linea + "\n")
        
        self.txt_log.config(state="disabled")

        if es_valido:
            self.lbl_estado.config(text=f"✔ {mensaje_final}", bg="#28a745")
        else:
            self.lbl_estado.config(text=f"✘ {mensaje_final}", bg="#dc3545")