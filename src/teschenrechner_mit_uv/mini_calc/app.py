import tkinter as tk
from tkinter import messagebox

def calculate(op):
    """Führt die Berechnung aus und aktualisiert das UI."""
    try:
        # Werte holen
        val_a = entry_a.get()
        val_b = entry_b.get()

        # Prüfen, ob Felder leer sind
        if not val_a or not val_b:
            result_var.set("Bitte beide Felder füllen")
            result_label.config(fg="orange")
            return

        a = float(val_a)
        b = float(val_b)
        res = 0.0

        # Berechnung
        if op == '+':
            res = a + b
        elif op == '-':
            res = a - b
        elif op == '*':
            res = a * b
        elif op == '/':
            if b == 0:
                result_var.set("Fehler: Durch 0 teilen!")
                result_label.config(fg="red")
                return
            res = a / b

        # Ergebnis formatieren (keine .0 bei ganzen Zahlen)
        if res.is_integer():
            res_text = f"= {int(res)}"
        else:
            res_text = f"= {res:.2f}" # Auf 2 Stellen runden

        result_var.set(res_text)
        result_label.config(fg="#27ae60") # Grün für Erfolg

    except ValueError:
        result_var.set("Fehler: Nur Zahlen erlaubt")
        result_label.config(fg="red")

# ===================================================================
# Hauptfenster Konfiguration
# ===================================================================
root = tk.Tk()
root.title("Rechner")
root.geometry("400x500")
root.configure(bg="#f0f2f5") # Heller, moderner Hintergrund

# Schriftarten definieren
FONT_MAIN = ("Helvetica", 12)
FONT_BOLD = ("Helvetica", 14, "bold")
FONT_RESULT = ("Helvetica", 20, "bold")

# ===================================================================
# UI Elemente
# ===================================================================

# --- Titel ---
header_frame = tk.Frame(root, bg="#f0f2f5")
header_frame.pack(pady=20)
tk.Label(header_frame, text="Mini-Rechner", font=("Helvetica", 18, "bold"), 
         bg="#f0f2f5", fg="#333").pack()

# --- Eingabebereich (Container) ---
input_frame = tk.Frame(root, bg="#ffffff", bd=1, relief="solid")
input_frame.pack(pady=10, padx=20, fill="x")

# Zeile 1: Zahl A
tk.Label(input_frame, text="Zahl 1:", font=FONT_MAIN, bg="white").grid(row=0, column=0, padx=10, pady=15, sticky="w")
entry_a = tk.Entry(input_frame, font=FONT_MAIN, width=15, bd=2, relief="groove")
entry_a.grid(row=0, column=1, padx=10, pady=15)

# Zeile 2: Zahl B
tk.Label(input_frame, text="Zahl 2:", font=FONT_MAIN, bg="white").grid(row=1, column=0, padx=10, pady=15, sticky="w")
entry_b = tk.Entry(input_frame, font=FONT_MAIN, width=15, bd=2, relief="groove")
entry_b.grid(row=1, column=1, padx=10, pady=15)

# --- Buttons Bereich ---
# Wir nutzen einen eigenen Frame für die Buttons, um sie schön zu zentrieren
button_frame = tk.Frame(root, bg="#f0f2f5")
button_frame.pack(pady=20)

operators = [
    ('+', "#3498db"), # Blau
    ('-', "#e67e22"), # Orange
    ('*', "#9b59b6"), # Lila
    ('/', "#34495e")  # Dunkelgrau
]

# Buttons erstellen
for i, (op, color) in enumerate(operators):
    btn = tk.Button(
        button_frame, 
        text=op, 
        font=("Arial", 16, "bold"),
        bg=color, 
        fg="white", # Weiße Schrift
        width=4, 
        relief="flat",
        cursor="hand2", # Hand-Cursor beim Drüberfahren
        command=lambda o=op: calculate(o)
    )
    # Grid mit Abstand (padx) zwischen den Buttons
    btn.grid(row=0, column=i, padx=8)

# --- Ergebnis Bereich ---
result_frame = tk.Frame(root, bg="#f0f2f5")
result_frame.pack(pady=20, fill="x")

result_var = tk.StringVar()
result_var.set("Ergebnis...")

result_label = tk.Label(
    result_frame, 
    textvariable=result_var, 
    font=FONT_RESULT, 
    bg="#f0f2f5", 
    fg="#7f8c8d" # Standardmäßig grau
)
result_label.pack()

# ===================================================================
# Start
# ===================================================================
root.mainloop()