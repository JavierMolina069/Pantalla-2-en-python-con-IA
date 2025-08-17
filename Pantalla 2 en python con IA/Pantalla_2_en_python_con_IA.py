import tkinter as tk
from tkinter import ttk

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Inicio de Sesión - Javier")
ventana.geometry("500x500")
ventana.config(bg="#1e1e2f")  # Fondo oscuro elegante
ventana.resizable(False, False)

# ==================== ESTILOS ====================
style = ttk.Style()
style.theme_use("clam")

style.configure("TLabel",
                font=("Segoe UI", 12),
                background="#1e1e2f",
                foreground="white")

style.configure("TEntry",
                font=("Segoe UI", 11),
                padding=5)

style.configure("TButton",
                font=("Segoe UI", 11, "bold"),
                foreground="white",
                background="#3a86ff",
                padding=10)

style.map("TButton",
          background=[("active", "#2663d4")])

# ==================== CABECERA ====================
titulo = tk.Label(ventana, text="Bienvenido", font=("Segoe UI", 20, "bold"), bg="#1e1e2f", fg="white")
titulo.pack(pady=20)

subtitulo = tk.Label(ventana, text="Inicia sesión en tu cuenta", font=("Segoe UI", 12), bg="#1e1e2f", fg="#cccccc")
subtitulo.pack(pady=5)

# Marco para formulario
frame = tk.Frame(ventana, bg="#2a2a40", bd=0, relief=tk.FLAT)
frame.pack(pady=30, padx=20)

# ==================== CAMPOS ====================
usuario_label = ttk.Label(frame, text="Usuario:")
usuario_label.grid(row=0, column=0, sticky="w", pady=10, padx=10)

usuario_entry = ttk.Entry(frame, width=30)
usuario_entry.grid(row=0, column=1, pady=10, padx=10)

password_label = ttk.Label(frame, text="Contraseña:")
password_label.grid(row=1, column=0, sticky="w", pady=10, padx=10)

password_entry = ttk.Entry(frame, width=30, show="●")
password_entry.grid(row=1, column=1, pady=10, padx=10)

# ==================== BOTONES ====================
login_button = ttk.Button(frame, text="Iniciar Sesión")
login_button.grid(row=2, column=0, columnspan=2, pady=20)

register_button = ttk.Button(frame, text="Registrarse")
register_button.grid(row=3, column=0, columnspan=2, pady=5)

# ==================== PIE DE PÁGINA ====================
footer = tk.Label(ventana, text="© 2025 Javier | Proyecto Tkinter", font=("Segoe UI", 9), bg="#1e1e2f", fg="#888888")
footer.pack(side="bottom", pady=10)

ventana.mainloop()
