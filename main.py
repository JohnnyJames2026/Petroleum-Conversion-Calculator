# main.py
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

# =============================
# Conversion Logic
# =============================

# Base units for multiplicative conversions
base_units = {
    "Pressure": {  # base = psi
        "psi": 1,
        "bar": 14.5038,      # 1 bar = 14.5038 psi
        "kpa": 0.145038,     # 1 kPa = 0.145038 psi
        "pa": 0.000145038    # 1 Pa = 0.000145038 psi
    },
    "Volume": {  # base = bbl
        "bbl": 1,
        "m3": 6.28981,          # 1 m³ = 6.28981 bbl
        "gallon": 1/42,         # 1 gallon = 1/42 bbl
        "liter": 1/158.987      # 1 liter = 1/158.987 bbl
    },
    "Flow Rate": {  # base = bopd
        "bopd": 1,
        "m3_per_day": 6.28981,
        "m3_per_hour": 0.261242
    },
    "Density": {  # base = lb/ft³
    "lb_per_ft3": 1,             # 1 lb/ft³ = 1 lb/ft³
    "kg_per_m3": 0.06242796,     # 1 kg/m³ = 0.06242796 lb/ft³
    "g_per_cm3": 62.42796        # 1 g/cm³ = 62.42796 lb/ft³
},
    "Length": {  # base = ft
        "ft": 1,
        "m": 3.28084,
        "in": 1/12,
        "cm": 0.0328084
    },
    "Energy": {  # base = BTU
        "btu": 1,
        "joule": 0.000947817,
        "kwh": 3412.14
    },
    "Permeability": {  # base = darcy
        "darcy": 1,
        "mD": 1000,
        "nD": 1e9
    }
}

# Temperature functions
temperature_conversions = {
    "c_to_f": lambda c: (c * 9/5) + 32,
    "f_to_c": lambda f: (f - 32) * 5/9,
    "c_to_k": lambda c: c + 273.15,
    "k_to_c": lambda k: k - 273.15,
    "f_to_k": lambda f: (f - 32) * 5/9 + 273.15,
    "k_to_f": lambda k: (k - 273.15) * 9/5 + 32
}

# Gravity functions
gravity_conversions = {
    "api_to_sg": lambda api: 141.5 / (api + 131.5),
    "sg_to_api": lambda sg: (141.5 / sg) - 131.5
}

# GUI category dictionary
unit_categories = {
    "Pressure": list(base_units["Pressure"].keys()),
    "Volume": list(base_units["Volume"].keys()),
    "Flow Rate": list(base_units["Flow Rate"].keys()),
    "Density": list(base_units["Density"].keys()),
    "Length": list(base_units["Length"].keys()),
    "Energy": list(base_units["Energy"].keys()),
    "Permeability": list(base_units["Permeability"].keys()),
    "Temperature": ["c", "f", "k"],
    "Gravity": ["api", "sg"]
}

# =============================
# Conversion Function
# =============================
def convert_unit():
    try:
        value = float(entry_value.get())
    except ValueError:
        result_var.set("Invalid input")
        return

    from_unit = combo_from.get()
    to_unit = combo_to.get()
    category = category_combo.get()

    # Temperature
    temp_key = f"{from_unit}_to_{to_unit}"
    if category == "Temperature" and temp_key in temperature_conversions:
        result_var.set(f"{temperature_conversions[temp_key](value):.2f}")
        return

    # Gravity
    grav_key = f"{from_unit}_to_{to_unit}"
    if category == "Gravity" and grav_key in gravity_conversions:
        result_var.set(f"{gravity_conversions[grav_key](value):.4f}")
        return

    # Multiplicative units
    if category in base_units:
        units = base_units[category]
        if from_unit in units and to_unit in units:
            converted = value * units[from_unit] / units[to_unit]
            result_var.set(f"{converted:.6g}")
            return

    result_var.set("Conversion not supported")

# Copy result to clipboard
def copy_result():
    val = result_var.get()
    if val and val != "Invalid input" and val != "Conversion not supported":
        root.clipboard_clear()
        root.clipboard_append(val)
        messagebox.showinfo("Copied", f"Result {val} copied to clipboard")
    else:
        messagebox.showwarning("Warning", "Nothing to copy")

# =============================
# GUI Setup
# =============================
root = tk.Tk()
root.title("Petroleum Unit Converter")
root.geometry("750x450")
root.configure(bg="#f5f5f7")  # Light Apple-style background

# Fonts
label_font = ("Helvetica", 12, "bold")
entry_font = ("Helvetica", 16)
result_font = ("Helvetica", 24, "bold")
combo_font = ("Helvetica", 12)
btn_font = ("Helvetica", 12, "bold")

style = ttk.Style()
style.theme_use('clam')
style.configure("TCombobox",
                fieldbackground="#ffffff",
                background="#ffffff",
                foreground="#1e1e2f",
                font=combo_font)

# -----------------------------
# Left Panel
# -----------------------------
frame_left = tk.Frame(root, bg="#ffffff", bd=0, padx=20, pady=20)
frame_left.place(relx=0.05, rely=0.05, relwidth=0.4, relheight=0.85)

tk.Label(frame_left, text="Enter Value:", bg="#ffffff", fg="#1e1e2f", font=label_font).pack(pady=10)
entry_value = tk.Entry(frame_left, font=entry_font, justify="center", bg="#f0f0f5", fg="#1e1e2f", bd=0)
entry_value.pack(pady=10, fill="x")

tk.Label(frame_left, text="Category:", bg="#ffffff", fg="#1e1e2f", font=label_font).pack(pady=10)
category_combo = ttk.Combobox(frame_left, values=list(unit_categories.keys()), font=combo_font, justify="center")
category_combo.pack(pady=10, fill="x")

tk.Label(frame_left, text="From Unit:", bg="#ffffff", fg="#1e1e2f", font=label_font).pack(pady=10)
combo_from = ttk.Combobox(frame_left, font=combo_font, justify="center")
combo_from.pack(pady=10, fill="x")

# -----------------------------
# Right Panel
# -----------------------------
frame_right = tk.Frame(root, bg="#ffffff", bd=0, padx=20, pady=20)
frame_right.place(relx=0.55, rely=0.05, relwidth=0.4, relheight=0.85)

tk.Label(frame_right, text="To Unit:", bg="#ffffff", fg="#1e1e2f", font=label_font).pack(pady=10)
combo_to = ttk.Combobox(frame_right, font=combo_font, justify="center")
combo_to.pack(pady=10, fill="x")

tk.Label(frame_right, text="Result:", bg="#ffffff", fg="#1e1e2f", font=label_font).pack(pady=10)
result_var = tk.StringVar()
result_label = tk.Label(frame_right, textvariable=result_var, font=result_font,
                        bg="#f0f0f5", fg="#007aff", bd=0, relief="flat")
result_label.pack(pady=20, fill="both", expand=True)

# Copy button
copy_btn = tk.Button(frame_right, text="Copy Result", font=btn_font, bg="#007aff", fg="#ffffff",
                     activebackground="#005bb5", activeforeground="#ffffff", command=copy_result)
copy_btn.pack(pady=10)

# -----------------------------
# Dynamic Unit Dropdowns
# -----------------------------
def update_units(event):
    selected = category_combo.get()
    units = unit_categories.get(selected, [])
    combo_from['values'] = units
    combo_to['values'] = units
    if units:
        combo_from.set(units[0])
        combo_to.set(units[0])

category_combo.bind("<<ComboboxSelected>>", update_units)

# -----------------------------
# Real-time Conversion
# -----------------------------
entry_value.bind("<KeyRelease>", lambda event: convert_unit())
combo_from.bind("<<ComboboxSelected>>", lambda event: convert_unit())
combo_to.bind("<<ComboboxSelected>>", lambda event: convert_unit())

# =============================
# Run App
# =============================
root.mainloop()
