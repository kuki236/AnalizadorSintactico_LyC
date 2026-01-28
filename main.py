import tkinter as tk
from pantallas.interfaz import AplicacionGUI

if __name__ == "__main__":
    root = tk.Tk()
    
    app = AplicacionGUI(root)
    
    root.mainloop()