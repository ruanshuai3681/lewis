import tkinter as tk
from tkinter import messagebox, simpledialog
import random
import time
import math

# ===========================
#   🎨 FUN & VIBRANT THEME
# ===========================
THEME = {
    "bg_gradient_1": "#8EC5FC",  # Light Blue
    "bg_gradient_2": "#E0C3FC",  # Light Purple
    "card_bg": "#FFFFFF",
    "text_main": "#2c3e50",
    "banner_text": "#FF6B6B",  # Coral Red
    "accent": "#4834d4",  # Deep Blur
    "btn_default": "#686de0",  # Soft Blue
    "btn_hover": "#4834d4",
    "success": "#6ab04c",  # Grass Green
    "error": "#eb4d4b",  # Red
    "shadow": "#dcdde1"
}

# Try to use friendly fonts, fallback to standard if missing
HEAD_FONT = ("Comic Sans MS", 36, "bold")
SUB_FONT = ("Verdana", 16)
Q_FONT = ("Verdana", 40, "bold")
BTN_FONT = ("Verdana", 16, "bold")


# ===========================
#   🧠 CONFIGURABLE MATH ENGINE
# ===========================
class MathGenerator:
    """Generates questions based on Year Level difficulty"""

    @staticmethod
    def generate(year):
        # Weighted random choice of operation
        op = random.choice(["add", "sub", "mul", "div", "square"])

        # --- YEAR 3 (Easy) ---
        if year <= 3:
            if op == "add":
                a, b = random.randint(10, 50), random.randint(10, 50)
                return f"{a} + {b}", a + b
            elif op == "sub":
                a = random.randint(20, 50)
                b = random.randint(1, a)
                return f"{a} - {b}", a - b
            elif op == "mul":
                a, b = random.randint(2, 5), random.randint(2, 10)
                return f"{a} × {b}", a * b
            else:  # Simple div or fallback
                b = random.randint(2, 5)
                ans = random.randint(2, 5)
                return f"{b * ans} ÷ {b}", ans

        # --- YEAR 4 (Medium) ---
        elif year == 4:
            if op == "add":
                a, b = random.randint(50, 200), random.randint(20, 200)
                return f"{a} + {b}", a + b
            elif op == "sub":
                a = random.randint(100, 300)
                b = random.randint(20, 100)
                return f"{a} - {b}", a - b
            elif op == "mul":
                a, b = random.randint(3, 11), random.randint(3, 11)
                return f"{a} × {b}", a * b
            elif op == "div":
                b = random.randint(3, 9)
                ans = random.randint(5, 12)
                return f"{b * ans} ÷ {b}", ans
            else:
                # Simple squares for Year 4
                base = random.randint(2, 6)
                return f"{base}²", base ** 2

        # --- YEAR 5 (Harder) ---
        elif year == 5:
            if op == "add":
                a, b = random.randint(200, 999), random.randint(200, 999)
                return f"{a} + {b}", a + b
            elif op == "sub":
                a = random.randint(500, 1000)
                b = random.randint(200, a - 50)
                return f"{a} - {b}", a - b
            elif op == "mul":
                a, b = random.randint(6, 12), random.randint(6, 12)
                return f"{a} × {b}", a * b
            elif op == "div":
                b = random.randint(4, 12)
                ans = random.randint(10, 20)
                return f"{b * ans} ÷ {b}", ans
            else:
                base = random.randint(5, 12)
                return f"{base}²", base ** 2

        # --- YEAR 6+ (Challenge Mode!) ---
        else:
            if op == "add":
                # Big addition
                a, b = random.randint(1000, 5000), random.randint(1000, 5000)
                return f"{a} + {b}", a + b
            elif op == "sub":
                # Big subtraction
                a = random.randint(2000, 9000)
                b = random.randint(1000, a)
                return f"{a} - {b}", a - b
            elif op == "mul":
                # Hard Multiplication (e.g. 15 x 14)
                a, b = random.randint(11, 20), random.randint(11, 20)
                return f"{a} × {b}", a * b
            elif op == "div":
                # Hard Division
                b = random.randint(12, 20)
                ans = random.randint(12, 25)
                return f"{b * ans} ÷ {b}", ans
            else:
                # Squares
                base = random.randint(11, 20)
                return f"{base}²", base ** 2

    @staticmethod
    def generate_options(answer):
        """Generates smart wrong answers close to the real one"""
        try:
            val = int(answer)
        except:
            return [str(answer), "0", "1", "100"]

        options = {val}
        while len(options) < 4:
            # Generate wrong answers that are close (+- 1 to 10)
            offset = random.choice([-10, -5, -2, -1, 1, 2, 5, 10])
            fake = val + offset
            if fake >= 0:
                options.add(fake)

        opt_list = list(options)
        random.shuffle(opt_list)
        return opt_list


# ===========================
#   💥 VISUAL EFFECTS (Confetti)
# ===========================
class ConfettiSystem:
    def __init__(self, canvas):
        self.canvas = canvas
        self.particles = []
        self.running = False

    def explode(self, x, y):
        colors = ["#f1c40f", "#e74c3c", "#9b59b6", "#3498db", "#2ecc71"]
        for _ in range(50):
            self.particles.append({
                "x": x, "y": y,
                "vx": random.uniform(-5, 5),
                "vy": random.uniform(-10, -2),
                "grav": 0.2,
                "color": random.choice(colors),
                "size": random.randint(4, 8)
            })
        if not self.running:
            self.animate()

    def animate(self):
        self.running = True
        if not self.particles:
            self.running = False
            return

        self.canvas.delete("confetti")

        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()

        keep_particles = []
        for p in self.particles:
            p["x"] += p["vx"]
            p["y"] += p["vy"]
            p["vy"] += p["grav"]

            if 0 < p["x"] < width and p["y"] < height:
                self.canvas.create_oval(
                    p["x"], p["y"], p["x"] + p["size"], p["y"] + p["size"],
                    fill=p["color"], outline="", tags="confetti"
                )
                keep_particles.append(p)

        self.particles = keep_particles
        if self.particles:
            self.canvas.after(20, self.animate)
        else:
            self.running = False


# ===========================
#   🔘 CUSTOM 3D BUTTON
# ===========================
class KidButton(tk.Canvas):
    def __init__(self, parent, text, command, color=THEME["btn_default"], width=200, height=60):
        super().__init__(parent, width=width, height=height, bg=parent["bg"], highlightthickness=0)
        self.command = command
        self.text_val = text
        self.base_color = color
        self.width = width
        self.height = height
        self.active = True

        # Bindings
        self.bind("<Button-1>", self._on_press)
        self.bind("<ButtonRelease-1>", self._on_release)
        self.bind("<Enter>", self._on_hover)
        self.bind("<Leave>", self._on_leave)

        self.draw(offset=4)  # Initial state with shadow

    def draw(self, offset=4, fill_color=None):
        self.delete("all")
        if fill_color is None: fill_color = self.base_color

        # Round rectangle helper
        r = 20  # radius
        w, h = self.width, self.height

        # Draw Shadow (Darker version of color)
        # We simulate shadow by drawing a dark rect lower down
        self.create_polygon(
            self._rounded_rect_coords(0, offset, w, h + offset, r),
            fill="#bdc3c7", smooth=True
        )

        # Draw Main Button
        self.top_poly = self.create_polygon(
            self._rounded_rect_coords(0, 0, w, h, r),
            fill=fill_color, smooth=True, outline="#ecf0f1", width=2
        )

        # Text
        self.create_text(w / 2, h / 2, text=self.text_val, font=BTN_FONT, fill="white")

    def _rounded_rect_coords(self, x1, y1, x2, y2, r):
        return [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r, x2, y2 - r, x2, y2, x2 - r, y2, x1 + r, y2, x1, y2, x1,
                y2 - r, x1, y1 + r, x1, y1]

    def _on_press(self, event):
        if not self.active: return
        self.draw(offset=1, fill_color=THEME["accent"])  # "Push" effect

    def _on_release(self, event):
        if not self.active: return
        self.draw(offset=4, fill_color=THEME["btn_hover"])
        self.command()

    def _on_hover(self, event):
        if not self.active: return
        self.config(cursor="hand2")
        self.draw(offset=4, fill_color=THEME["btn_hover"])

    def _on_leave(self, event):
        if not self.active: return
        self.config(cursor="")
        self.draw(offset=4, fill_color=self.base_color)

    def set_text(self, text):
        self.text_val = text
        self.draw()

    def set_color(self, color):
        self.draw(fill_color=color)

    def disable(self):
        self.active = False
        self.draw(offset=2, fill_color="#95a5a6")  # Grey

    def enable(self):
        self.active = True
        self.draw(offset=4, fill_color=self.base_color)


# ===========================
#   🏠 MAIN APPLICATION
# ===========================
class LewisPlayground:
    def __init__(self, root):
        self.root = root
        self.root.title("Lewis' Math Playground 🚀")
        self.root.geometry("900x700")
        self.root.configure(bg=THEME["bg_gradient_1"])

        # --- GAME STATE ---
        self.year_level = 3
        self.score = 0
        self.q_count = 0
        self.total_q = 10
        self.current_q = None
        self.current_ans = 0
        self.option_buttons = []

        # Ask for settings immediately
        self.ask_difficulty()

        # --- UI LAYOUT ---
        self._build_ui()
        self.confetti = ConfettiSystem(self.bg_canvas)
        self.load_question()

    def ask_difficulty(self):
        # A simple dialog to set the difficulty
        year = simpledialog.askinteger("Settings", "What Year Level are you?\n(3, 4, 5, or 6)", minvalue=3, maxvalue=6)
        if year:
            self.year_level = year
        else:
            self.year_level = 3  # Default

    def _build_ui(self):
        # 1. Background Canvas (for decoration)
        self.bg_canvas = tk.Canvas(self.root, bg=THEME["bg_gradient_1"], highlightthickness=0)
        self.bg_canvas.place(x=0, y=0, relwidth=1, relheight=1)

        # Draw some decorative bubbles
        for _ in range(20):
            x = random.randint(0, 900)
            y = random.randint(0, 700)
            s = random.randint(20, 80)
            self.bg_canvas.create_oval(x, y, x + s, y + s, fill="white", stipple="gray25", outline="")

        # 2. THE BANNER
        banner_frame = tk.Frame(self.root, bg=THEME["bg_gradient_1"])
        banner_frame.pack(pady=20)

        tk.Label(banner_frame, text="✨ Lewis' Math Playground ✨",
                 font=HEAD_FONT, fg=THEME["banner_text"], bg=THEME["bg_gradient_1"]).pack()

        self.lbl_subtitle = tk.Label(banner_frame, text=f"Year {self.year_level} Challenge",
                                     font=SUB_FONT, fg="white", bg=THEME["bg_gradient_1"])
        self.lbl_subtitle.pack()

        # 3. Main Game Card
        self.card = tk.Frame(self.root, bg=THEME["card_bg"], padx=40, pady=40)
        self.card.pack(expand=True)

        # Add a "frame" border effect using pack options or a wrapper
        self.card.config(highlightbackground=THEME["accent"], highlightthickness=3)

        # Question Text
        self.lbl_question = tk.Label(self.card, text="Ready?", font=Q_FONT,
                                     fg=THEME["text_main"], bg=THEME["card_bg"])
        self.lbl_question.pack(pady=(10, 30))

        # Options Grid
        self.opt_frame = tk.Frame(self.card, bg=THEME["card_bg"])
        self.opt_frame.pack()

        # Create 2x2 Buttons
        for i in range(4):
            btn = KidButton(self.opt_frame, text="",
                            command=lambda x=i: self.check_answer(x))
            self.option_buttons.append(btn)

            r, c = divmod(i, 2)
            btn.grid(row=r, column=c, padx=15, pady=15)

        # Footer (Score)
        self.lbl_score = tk.Label(self.card, text="Score: 0", font=SUB_FONT,
                                  fg=THEME["accent"], bg=THEME["card_bg"])
        self.lbl_score.pack(pady=20)

    def load_question(self):
        if self.q_count >= self.total_q:
            self.game_over()
            return

        self.q_count += 1
        q_text, ans = MathGenerator.generate(self.year_level)
        self.current_ans = ans

        self.lbl_question.config(text=f"{q_text} = ?")

        options = MathGenerator.generate_options(ans)
        self.current_options = options  # Save logic

        for i, btn in enumerate(self.option_buttons):
            btn.set_text(str(options[i]))
            btn.set_color(THEME["btn_default"])
            btn.enable()

    def check_answer(self, idx):
        selected = self.current_options[idx]

        # Disable interaction temporarily
        for btn in self.option_buttons:
            btn.disable()

        if selected == self.current_ans:
            # Correct!
            self.score += 1
            self.lbl_score.config(text=f"Score: {self.score} / {self.q_count}")
            self.option_buttons[idx].set_color(THEME["success"])

            # Fun Trigger: Confetti on center of screen
            self.confetti.explode(450, 350)

            self.root.after(1000, self.load_question)
        else:
            # Wrong
            self.option_buttons[idx].set_color(THEME["error"])
            # Highlight the correct one
            try:
                corr_idx = self.current_options.index(self.current_ans)
                self.option_buttons[corr_idx].set_color(THEME["success"])
            except:
                pass

            self.root.after(2000, self.load_question)

    def game_over(self):
        # Clear card and show result
        for widget in self.card.winfo_children():
            widget.destroy()

        tk.Label(self.card, text="🎉 GAME OVER! 🎉", font=HEAD_FONT,
                 fg=THEME["accent"], bg=THEME["card_bg"]).pack(pady=20)

        tk.Label(self.card, text=f"You got {self.score} out of {self.total_q}!",
                 font=SUB_FONT, bg=THEME["card_bg"]).pack()

        if self.score >= 8:
            msg = "Lewis is a MATH GENIUS! 🧠"
            self.confetti.explode(450, 350)
            self.confetti.explode(300, 350)
            self.confetti.explode(600, 350)
        else:
            msg = "Good practice! Try again to beat your score!"

        tk.Label(self.card, text=msg, font=SUB_FONT, fg=THEME["text_main"], bg=THEME["card_bg"]).pack(pady=20)

        # Reset Button (Standard tk button for simplicity here)
        tk.Button(self.card, text="Play Again 🔄", font=BTN_FONT, bg=THEME["accent"], fg="white",
                  command=self.restart).pack(pady=10)

    def restart(self):
        self.root.destroy()
        main()


def main():
    root = tk.Tk()
    app = LewisPlayground(root)
    root.mainloop()


if __name__ == "__main__":
    main()
