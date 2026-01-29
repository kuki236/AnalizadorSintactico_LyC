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

        self.palabras_clave = ['si', 'sino', 'finsi', 'mientras', 'finmientras', 'hacer', 'finhacer']

        self.root.columnconfigure(0, weight=1) 
        self.root.columnconfigure(1, weight=1)
        self.root.rowconfigure(1, weight=1)

        lbl_titulo = tk.Label(root, text="ANALIZADOR SINTÁCTICO PDA", font=("Arial", 16, "bold"), bg="#333", fg="white", pady=10)
        lbl_titulo.grid(row=0, column=0, columnspan=2, sticky="ew")

        frame_izq = tk.Frame(root, bg="#f0f0f0", padx=10, pady=10)
        frame_izq.grid(row=1, column=0, sticky="nsew")

        tk.Label(frame_izq, text="CÓDIGO FUENTE:", font=("Arial", 10, "bold"), bg="#f0f0f0").pack(anchor="w")
        
        frame_editor = tk.Frame(frame_izq, bg="#f0f0f0")
        frame_editor.pack(fill="both", expand=True, pady=5)

        self.txt_lineas = tk.Text(frame_editor, width=4, font=("Consolas", 11),
                                  bg="#e0e0e0", fg="#666", state="disabled",
                                  padx=5, takefocus=0, borderwidth=0)
        self.txt_lineas.pack(side="left", fill="y")

        self.txt_entrada = tk.Text(frame_editor, font=("Consolas", 11), height=20, wrap="none")
        self.txt_entrada.pack(side="left", fill="both", expand=True)
        
        self.txt_entrada.tag_config("keyword", foreground="#0066CC", font=("Consolas", 11, "bold"))
        
        self.txt_entrada.insert("1.0", "si\n   mientras\n   finmientras\nfinsi")
        
        self.txt_entrada.bind("<Return>", self.auto_identar)
        self.txt_entrada.bind("<Tab>", self.insertar_tab)
        self.txt_entrada.bind("<KeyRelease>", self.actualizar_numeros_linea)
        self.txt_entrada.bind("<KeyRelease>", self.resaltar_sintaxis, add="+")

        self.actualizar_numeros_linea()
        self.resaltar_sintaxis()

        frame_botones = tk.Frame(frame_izq, bg="#f0f0f0")
        frame_botones.pack(fill="x", pady=10)

        self.btn_analizar = tk.Button(frame_botones, text="▶ ANALIZAR CÓDIGO", font=("Arial", 12, "bold"), 
                                      bg="#007acc", fg="white", command=self.ejecutar_analisis, cursor="hand2")
        self.btn_analizar.pack(side="left", fill="x", expand=True, padx=(0, 5))

        btn_limpiar = tk.Button(frame_botones, text="🗑 LIMPIAR", font=("Arial", 10),
                               bg="#6c757d", fg="white", command=self.limpiar_codigo, cursor="hand2")
        btn_limpiar.pack(side="left", padx=(5, 0))

        frame_der = tk.Frame(root, bg="#1e1e1e", padx=10, pady=10)
        frame_der.grid(row=1, column=1, sticky="nsew")

        tk.Label(frame_der, text="RESULTADO DEL ANÁLISIS:", font=("Arial", 10, "bold"), bg="#1e1e1e", fg="white").pack(anchor="w")

        self.txt_log = tk.Text(frame_der, font=("Consolas", 10), bg="#2d2d2d", fg="#90EE90", state="disabled")
        self.txt_log.pack(fill="both", expand=True, pady=5)

        self.txt_log.tag_config("exito", foreground="#90EE90")
        self.txt_log.tag_config("error", foreground="#FF6B6B")
        self.txt_log.tag_config("warning", foreground="#FFD93D")
        self.txt_log.tag_config("info", foreground="#6BCF7F")

        self.lbl_estado = tk.Label(frame_der, text="ESPERANDO...", font=("Arial", 14, "bold"), bg="#444", fg="white", pady=5)
        self.lbl_estado.pack(fill="x")

    def actualizar_numeros_linea(self, event=None):
        lineas = self.txt_entrada.get("1.0", "end-1c").split("\n")
        numeros = "\n".join(str(i) for i in range(1, len(lineas) + 1))
        
        self.txt_lineas.config(state="normal")
        self.txt_lineas.delete("1.0", "end")
        self.txt_lineas.insert("1.0", numeros)
        self.txt_lineas.config(state="disabled")

    def resaltar_sintaxis(self, event=None):
        self.txt_entrada.tag_remove("keyword", "1.0", "end")
        
        for palabra in self.palabras_clave:
            inicio = "1.0"
            while True:
                pos = self.txt_entrada.search(r'\m' + palabra + r'\M', inicio, 
                                             stopindex="end", regexp=True)
                if not pos:
                    break
                fin = f"{pos}+{len(palabra)}c"
                self.txt_entrada.tag_add("keyword", pos, fin)
                inicio = fin

    def auto_identar(self, event):
        linea_actual = self.txt_entrada.get("insert linestart", "insert")
        espacios = len(linea_actual) - len(linea_actual.lstrip())
        
        self.txt_entrada.insert("insert", "\n" + " " * espacios)
        self.actualizar_numeros_linea()
        return "break"

    def insertar_tab(self, event):
        self.txt_entrada.insert("insert", "   ")
        return "break"

    def limpiar_codigo(self):
        self.txt_entrada.delete("1.0", "end")
        self.txt_log.config(state="normal")
        self.txt_log.delete("1.0", "end")
        self.txt_log.config(state="disabled")
        self.lbl_estado.config(text="ESPERANDO...", bg="#444")
        self.actualizar_numeros_linea()

    def ejecutar_analisis(self):
        codigo = self.txt_entrada.get("1.0", tk.END)
        
        tokens = self.scanner.obtener_tokens(codigo)
        
        es_valido, lista_logs, mensaje_final = self.pda.validar(tokens)

        self.txt_log.config(state="normal")
        self.txt_log.delete("1.0", tk.END) 
        
        for linea in lista_logs:
            if "ERROR" in linea:
                self.txt_log.insert("end", linea + "\n", "error")
            elif "ACCIÓN" in linea:
                self.txt_log.insert("end", linea + "\n", "info")
            elif "INICIO" in linea or "tokens detectados" in linea:
                self.txt_log.insert("end", linea + "\n", "warning")
            else:
                self.txt_log.insert("end", linea + "\n", "exito")
        
        self.txt_log.config(state="disabled")

        if es_valido:
            self.lbl_estado.config(text=f"✔ {mensaje_final}", bg="#28a745")
        else:
            self.lbl_estado.config(text=f"✘ {mensaje_final}", bg="#dc3545")


if __name__ == "__main__":
    root = tk.Tk()
    app = AplicacionGUI(root)
    root.mainloop()
