# main.py
import tkinter as tk
from tkinter import ttk
from petro_unit_conv import conversion_factors, temperature_conversions, gravity_conversions

# -----------------------------
# Helper function to perform conversion
# -----------------------------
def convert_unit():
    try:
        value = float(entry_value.get())
    except ValueError:
        result_var.set("Invalid input")
        return

    from_unit = combo_from.get()
    to_unit = combo_to.get()

    # -----------------------------
    # Check in conversion_factors (multiplicative)
    # -----------------------------
    for category, conversions in conversion_factors.items():
        key = f"{from_unit}_to_{to_unit}"
        if key in conversions:
            converted = value * conversions[key]
            result_var.set(f"{converted:.6g}")
            return

    # -----------------------------
    # Check temperature functions
    # -----------------------------
    if f"{from_unit}_to_{to_unit}" in temperature_conversions:
        func = temperature_conversions[f"{from_unit}_to_{to_unit}"]
        converted = func(value)
        result_var.set(f"{converted:.2f}")
        return

    # -----------------------------
    # Check gravity functions (API ↔ SG)
    # -----------------------------
    if f"{from_unit}_to_{to_unit}" in gravity_conversions:
        func = gravity_conversions[f"{from_unit}_to_{to_unit}"]
        converted = func(value)
        result_var.set(f"{converted:.4f}")
        return

    # If no conversion found
    result_var.set("Conversion not supported")

# -----------------------------
# Collect all unit names for dropdowns
# -----------------------------
unit_list = []

# From conversion_factors
for category in conversion_factors:
    for key in conversion_factors[category]:
        parts = key.split("_to_")
        unit_list.extend(parts)

# From temperature and gravity functions
unit_list.extend([key.split("_to_")[0] for key in temperature_conversions])
unit_list.extend([key.split("_to_")[0] for key in gravity_conversions])

unit_list = sorted(list(set(unit_list)))  # remove duplicates and sort

# -----------------------------
# Build GUI
# -----------------------------
root = tk.Tk()
root.title("Petroleum Unit Converter")
root.geometry("500x250")

# Left panel (input)
tk.Label(root, text="Value:").grid(row=0, column=0, padx=5, pady=5)
entry_value = tk.Entry(root)
entry_value.grid(row=0, column=1, padx=5, pady=5)

tk.Label(root, text="From Unit:").grid(row=1, column=0, padx=5, pady=5)
combo_from = ttk.Combobox(root, values=unit_list)
combo_from.grid(row=1, column=1, padx=5, pady=5)

# Right panel (output)
tk.Label(root, text="To Unit:").grid(row=2, column=0, padx=5, pady=5)
combo_to = ttk.Combobox(root, values=unit_list)
combo_to.grid(row=2, column=1, padx=5, pady=5)

tk.Label(root, text="Result:").grid(row=3, column=0, padx=5, pady=5)
result_var = tk.StringVar()
result_label = tk.Label(root, textvariable=result_var, width=20, relief="sunken")
result_label.grid(row=3, column=1, padx=5, pady=5)

# Convert button
convert_btn = tk.Button(root, text="Convert", command=convert_unit)
convert_btn.grid(row=4, column=1, pady=15)

root.mainloop()
