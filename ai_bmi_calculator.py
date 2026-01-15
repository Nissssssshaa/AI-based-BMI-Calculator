import tkinter as tk
from tkinter import messagebox
from tkinter import ttk


class AIBMICalculator:
    """
    AI-Based BMI Calculator with Health Recommendations
    """

    def __init__(self, root):
        self.root = root
        self.root.title("AI-Based BMI Calculator")
        self.root.geometry("420x420")
        self.root.resizable(False, False)

        self._setup_ui()

    def _setup_ui(self):
        title = tk.Label(
            self.root,
            text="AI-Based BMI Calculator",
            font=("Segoe UI", 18, "bold"),
            fg="#2c3e50"
        )
        title.pack(pady=15)

        frame = ttk.Frame(self.root, padding=20)
        frame.pack(fill="both", expand=True)

        # Height
        ttk.Label(frame, text="Height (cm):").grid(row=0, column=0, sticky="w", pady=8)
        self.height_entry = ttk.Entry(frame, width=20)
        self.height_entry.grid(row=0, column=1)

        # Weight
        ttk.Label(frame, text="Weight (kg):").grid(row=1, column=0, sticky="w", pady=8)
        self.weight_entry = ttk.Entry(frame, width=20)
        self.weight_entry.grid(row=1, column=1)

        # Age
        ttk.Label(frame, text="Age:").grid(row=2, column=0, sticky="w", pady=8)
        self.age_entry = ttk.Entry(frame, width=20)
        self.age_entry.grid(row=2, column=1)

        # Button
        calculate_btn = ttk.Button(
            frame,
            text="Analyze BMI",
            command=self.calculate_bmi
        )
        calculate_btn.grid(row=3, column=0, columnspan=2, pady=15)

        # Output
        self.result_label = tk.Label(
            self.root,
            text="",
            font=("Segoe UI", 11),
            justify="left",
            fg="#34495e"
        )
        self.result_label.pack(pady=10)

    def calculate_bmi(self):
        try:
            height_cm = float(self.height_entry.get())
            weight_kg = float(self.weight_entry.get())
            age = int(self.age_entry.get())

            if height_cm <= 0 or weight_kg <= 0 or age <= 0:
                raise ValueError

            bmi = weight_kg / ((height_cm / 100) ** 2)
            category, advice = self.ai_health_advice(bmi, age)

            self.result_label.config(
                text=(
                    f"BMI: {bmi:.2f}\n"
                    f"Category: {category}\n\n"
                    f"AI Health Advice:\n{advice}"
                )
            )

        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid numeric values.")

    def ai_health_advice(self, bmi, age):
        """
        AI-style decision logic for health recommendations
        """
        if bmi < 18.5:
            return (
                "Underweight",
                "Increase calorie intake with nutritious foods. "
                "Include strength training and consult a healthcare professional."
            )

        elif 18.5 <= bmi < 24.9:
            return (
                "Normal Weight",
                "Great job! Maintain a balanced diet, regular exercise, and proper sleep."
            )

        elif 25 <= bmi < 29.9:
            if age > 40:
                return (
                    "Overweight",
                    "Focus on low-impact exercises, portion control, and regular health checkups."
                )
            return (
                "Overweight",
                "Increase physical activity, reduce processed foods, and stay consistent."
            )

        else:
            return (
                "Obese",
                "High health risk detected. AI strongly recommends a structured diet plan, "
                "daily exercise, and medical consultation."
            )


def main():
    root = tk.Tk()
    app = AIBMICalculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()
