
import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt

# ---------------- COLORS ----------------
BG = "#F3F4EE"
CARD = "#FFFFFF"
SLATE = "#283D3B"
SAGE = "#52796F"
LAVENDER = "#B8A9D9"
GOLD = "#D9B86C"
TEXT = "#283D3B"
MUTED = "#718096"

# ---------------- BMI CALCULATION ----------------
def calculate_bmi():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())
        age = int(age_entry.get())

        if weight <= 0 or height <= 0 or age <= 0:
            messagebox.showerror("Invalid Input", "Enter positive values.")
            return

        if age > 120:
            messagebox.showerror("Invalid Age", "Please enter a valid age.")
            return

        bmi = weight / (height ** 2)

        result_label.config(
            text=f"Calculated BMI: {bmi:.2f}"
        )

        if age >= 20:
            category = adult_category(bmi)
            category_label.config(text=category)

            nutrition_label.config(
                text=general_nutrition()
            )
        else:
            category_label.config(
                text="BMI interpretation requires age-specific assessment"
            )

            nutrition_label.config(
                text=teen_nutrition()
            )

        show_chart(bmi)

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter valid numeric values for weight, height and age."
        )


# ---------------- ADULT BMI CATEGORY ----------------
def adult_category(bmi):
    if bmi < 18.5:
        return "Adult reference category: Below 18.5"
    elif bmi < 25:
        return "Adult reference category: 18.5 to 24.9"
    elif bmi < 30:
        return "Adult reference category: 25 to 29.9"
    else:
        return "Adult reference category: 30 or above"


# ---------------- GENERAL NUTRITION ----------------
def general_nutrition():
    return (
        "GENERAL BALANCED NUTRITION\n\n"
        "• Include a variety of fruits and vegetables.\n"
        "• Eat grains, pulses and other foods that provide energy.\n"
        "• Include protein foods such as beans, lentils,\n"
        "  dairy, eggs or other suitable options.\n"
        "• Drink water regularly.\n"
        "• Enjoy regular, balanced meals.\n"
        "• Sleep well and stay physically active in ways\n"
        "  that feel comfortable.\n\n"
        "BMI is only one measurement and does not\n"
        "diagnose overall health."
    )


def teen_nutrition():
    return (
        "GENERAL NUTRITION INFORMATION\n\n"
        "BMI interpretation for people under 20 requires\n"
        "age-specific growth references and appropriate\n"
        "clinical assessment.\n\n"
        "General wellbeing tips:\n"
        "• Eat a variety of foods.\n"
        "• Include fruits, vegetables and grains.\n"
        "• Include protein-rich foods.\n"
        "• Drink water regularly.\n"
        "• Get enough sleep.\n"
        "• Enjoy movement that feels comfortable.\n\n"
        "This calculator does not determine whether\n"
        "your BMI is healthy or unhealthy."
    )


# ---------------- CHART ----------------
def show_chart(bmi):
    plt.figure(figsize=(8, 4.5))

    if int(age_entry.get()) >= 20:
        labels = [
            "Below 18.5",
            "18.5–24.9",
            "25–29.9",
            "30+"
        ]

        ranges = [18.5, 24.9, 29.9, 30]

        plt.bar(
            labels,
            ranges,
            label="Adult reference values"
        )

        plt.axhline(
            bmi,
            linestyle="--",
            label=f"Calculated BMI: {bmi:.2f}"
        )

        plt.title("Illustrative Adult BMI Reference Values")
        plt.ylabel("BMI")
        plt.xlabel("Adult reference ranges")

    else:
        plt.bar(
            ["Calculated BMI"],
            [bmi],
            label="Calculated value"
        )

        plt.title("BMI Calculation - Educational Display")
        plt.ylabel("BMI value")

    plt.legend()
    plt.tight_layout()
    plt.show()


# ---------------- CLEAR ----------------
def clear_fields():
    weight_entry.delete(0, tk.END)
    height_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)

    gender_var.set("Select Gender")

    result_label.config(text="Your result will appear here")
    category_label.config(text="")

    nutrition_label.config(
        text="Nutrition information will appear here."
    )


# ---------------- MAIN WINDOW ----------------
root = tk.Tk()
root.title("BMI Calculator Pro")
root.geometry("900x760")
root.minsize(800, 700)
root.configure(bg=BG)

# ---------------- HEADER ----------------
header = tk.Frame(
    root,
    bg=SLATE,
    height=110
)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="BMI CALCULATOR",
    font=("Segoe UI", 25, "bold"),
    bg=SLATE,
    fg="#FFFFFF"
).pack(pady=(20, 5))

tk.Label(
    header,
    text="Health Metrics • Educational Tool",
    font=("Segoe UI", 11),
    bg=SLATE,
    fg="#D1E5DD"
).pack()

# ---------------- MAIN CONTENT ----------------
main = tk.Frame(root, bg=BG)
main.pack(fill="both", expand=True, padx=30, pady=20)

# ---------------- INPUT CARD ----------------
input_card = tk.Frame(
    main,
    bg=CARD,
    highlightbackground="#DCE4DF",
    highlightthickness=1
)
input_card.pack(fill="x", pady=(0, 15))

tk.Label(
    input_card,
    text="Enter Your Details",
    font=("Segoe UI", 17, "bold"),
    bg=CARD,
    fg=SLATE
).pack(pady=(15, 10))

form = tk.Frame(input_card, bg=CARD)
form.pack(padx=20, pady=10)

# Age
tk.Label(
    form,
    text="Age (years)",
    bg=CARD,
    fg=TEXT,
    font=("Segoe UI", 11)
).grid(row=0, column=0, sticky="w", padx=10, pady=8)

age_entry = ttk.Entry(form, width=25)
age_entry.grid(row=0, column=1, padx=10, pady=8)

# Gender
tk.Label(
    form,
    text="Gender",
    bg=CARD,
    fg=TEXT,
    font=("Segoe UI", 11)
).grid(row=1, column=0, sticky="w", padx=10, pady=8)

gender_var = tk.StringVar(value="Select Gender")

gender_combo = ttk.Combobox(
    form,
    textvariable=gender_var,
    values=["Male", "Female", "Prefer not to say"],
    state="readonly",
    width=23
)
gender_combo.grid(row=1, column=1, padx=10, pady=8)

# Weight
tk.Label(
    form,
    text="Weight (kg)",
    bg=CARD,
    fg=TEXT,
    font=("Segoe UI", 11)
).grid(row=2, column=0, sticky="w", padx=10, pady=8)

weight_entry = ttk.Entry(form, width=25)
weight_entry.grid(row=2, column=1, padx=10, pady=8)

# Height
tk.Label(
    form,
    text="Height (metres)",
    bg=CARD,
    fg=TEXT,
    font=("Segoe UI", 11)
).grid(row=3, column=0, sticky="w", padx=10, pady=8)

height_entry = ttk.Entry(form, width=25)
height_entry.grid(row=3, column=1, padx=10, pady=8)

# ---------------- BUTTONS ----------------
button_frame = tk.Frame(main, bg=BG)
button_frame.pack(pady=10)

calculate_button = tk.Button(
    button_frame,
    text="Calculate BMI",
    command=calculate_bmi,
    bg=SAGE,
    fg="white",
    font=("Segoe UI", 12, "bold"),
    width=18,
    relief="flat",
    cursor="hand2"
)
calculate_button.grid(row=0, column=0, padx=10)

clear_button = tk.Button(
    button_frame,
    text="Clear",
    command=clear_fields,
    bg=LAVENDER,
    fg=SLATE,
    font=("Segoe UI", 12, "bold"),
    width=12,
    relief="flat",
    cursor="hand2"
)
clear_button.grid(row=0, column=1, padx=10)

# ---------------- RESULT CARD ----------------
result_card = tk.Frame(
    main,
    bg=CARD,
    highlightbackground="#DCE4DF",
    highlightthickness=1
)
result_card.pack(fill="x", pady=10)

result_label = tk.Label(
    result_card,
    text="Your result will appear here",
    font=("Segoe UI", 19, "bold"),
    bg=CARD,
    fg=SAGE
)
result_label.pack(pady=15)

category_label = tk.Label(
    result_card,
    text="",
    font=("Segoe UI", 12, "bold"),
    bg=CARD,
    fg=SLATE,
    wraplength=750
)
category_label.pack(pady=5)

# ---------------- NUTRITION CARD ----------------
nutrition_card = tk.Frame(
    main,
    bg="#E8EEE9"
)
nutrition_card.pack(fill="both", expand=True, pady=10)

nutrition_label = tk.Label(
    nutrition_card,
    text="Nutrition information will appear here.",
    font=("Segoe UI", 11),
    bg="#E8EEE9",
    fg=TEXT,
    justify="left",
    anchor="nw",
    padx=20,
    pady=15,
    wraplength=760
)
nutrition_label.pack(fill="both", expand=True)

# ---------------- FOOTER ----------------
tk.Label(
    root,
    text="Educational tool • BMI alone does not determine health",
    bg=BG,
    fg=MUTED,
    font=("Segoe UI", 9)
).pack(pady=10)

root.mainloop()
