import tkinter as tk
from tkinter import messagebox, simpledialog
from tkinter import ttk
import random
import time
import requests  # ✅ NEW: for FreeAPI connection

# -----------------------------
# 🎨 MODERN PLAYFUL PALETTE (same as other apps)
# -----------------------------
C_BG_MAIN = "#CDF0EA"
C_HEADER = "#FFB6C1"
C_CARD = "#FFFFFF"
C_TEXT = "#36454F"
C_ACCENT_BTN = "#FFD700"
C_SKIP_BTN = "#A7BED3"
C_SUCCESS = "#8DDB8F"
C_ERROR = "#FF6961"
C_WARN = "#FFDAA3"
C_PURPLE_ACCENT = "#8A2BE2"
C_GLOW = "#4CAF50"
C_BASKET_TROUGH = "#E0F2F1"
C_BASKET_FILL = "#FFEFD5"

# 🔤 FUN FONTS
FONT_TITLE = ("Baloo Bhai 2", 30, "bold")
FONT_Q = ("Baloo Bhai 2", 28, "bold")
FONT_BTN = ("Baloo Bhai 2", 16, "bold")
FONT_NORMAL = ("Baloo Bhai 2", 16)


# ===========================
#   🧠 MATH LOGIC (NOW VIA FREEAPI, WITH LOCAL FALLBACK)
# ===========================
class MathGenerator:
    # Hypothetical FreeAPI endpoint for math questions.
    # Adjust this URL/params to match your actual FreeAPI math questions endpoint.
    BASE_URL = "https://api.freeapi.app/api/v1/public/math/questions/random"

    @staticmethod
    def generate(year):
        """
        Try to fetch a math question from FreeAPI.
        Expected JSON (example):

        {
          "statusCode": 200,
          "success": true,
          "data": {
              "question": "12 + 5",
              "answer": 17,
              "year": 3
          }
        }

        If anything fails, fall back to the original local generator
        so the app still works offline / when the API is down.
        """
        try:
            resp = requests.get(
                MathGenerator.BASE_URL,
                params={"year": year},
                timeout=5
            )
            resp.raise_for_status()
            data = resp.json()

            if isinstance(data, dict) and data.get("statusCode") == 200 and "data" in data:
                payload = data["data"]
                q_txt = payload.get("question") or payload.get("questionText")
                ans = payload.get("answer")

                if q_txt is not None and ans is not None:
                    return str(q_txt), ans
        except Exception:
            # Any error → fall back to local generation
            pass

        # ⬇️ Original local logic preserved as backup
        return MathGenerator._generate_local(year)

    @staticmethod
    def _generate_local(year):
        op = random.choice(["add", "sub", "mul", "div"])

        if year <= 3:
            limit = 20
        elif year == 4:
            limit = 50
        elif year == 5:
            limit = 100
        else:
            limit = 500

        if op == "add":
            a, b = random.randint(5, limit), random.randint(5, limit)
            return f"{a} + {b}", a + b
        elif op == "sub":
            a = random.randint(10, limit * 2)
            b = random.randint(5, a)
            return f"{a} - {b}", a - b
        elif op == "mul":
            m_lim = 5 if year <= 3 else (10 if year == 4 else 12)
            a, b = random.randint(2, m_lim), random.randint(2, m_lim)
            return f"{a} × {b}", a * b
        else:  # div
            d_lim = 5 if year <= 3 else 12
            b = random.randint(2, d_lim)
            ans = random.randint(2, 12)
            return f"{b * ans} ÷ {b}", ans

    @staticmethod
    def generate_options(answer):
        val = int(answer)
        options = {val}
        while len(options) < 4:
            offset = random.choice([-10, -5, -2, -1, 1, 2, 5, 10])
            fake = val + offset
            if fake >= 0:
                options.add(fake)
        lst = list(options)
        random.shuffle(lst)
        return lst


# ===========================
#   💥 CONFETTI / FIREWORKS SYSTEM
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
                "x": x,
                "y": y,
                "vx": random.uniform(-4, 4),
                "vy": random.uniform(-9, -3),
                "grav": 0.25,
                "color": random.choice(colors),
                "size": random.randint(4, 7)
            })
        if not self.running:
            self.animate()

    def animate(self):
        self.running = True
        if not self.particles:
            self.running = False
            self.canvas.delete("confetti")
            return

        self.canvas.delete("confetti")
        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()
        keep_particles = []
        for p in self.particles:
            p["x"] += p["vx"]
            p["y"] += p["vy"]
            p["vy"] += p["grav"]
            if 0 <= p["x"] <= width and 0 <= p["y"] <= height:
                self.canvas.create_oval(
                    p["x"],
                    p["y"],
                    p["x"] + p["size"],
                    p["y"] + p["size"],
                    fill=p["color"],
                    outline="",
                    tags="confetti"
                )
                keep_particles.append(p)
        self.particles = keep_particles
        if self.particles:
            self.canvas.after(20, self.animate)
        else:
            self.running = False
            self.canvas.delete("confetti")


# ===========================
#   🚀 MAIN APP
# ===========================
class LewisMathApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Lewis' Math Playground 🚀")
        self.root.geometry("900x700")
        self.root.configure(bg=C_BG_MAIN)

        # Config
        self.year_level = 3
        self.total_questions = 10

        self.score = 0
        self.q_index = 0
        self.stars = 0
        self.mistakes = 0

        self.start_time = time.time()
        self.timer_running = True

        self.current_ans = None
        self.current_opts = []
        self.option_buttons = []

        self.card_default_relx = 0.5
        self.card_default_rely = 0.55
        self.star_labels = []

        # Confetti
        self.confetti_canvas = None
        self.confetti = None

        if self.ask_settings():
            self._configure_styles()
            self._build_gui()
            self._start_game()
        else:
            self.root.destroy()

    def ask_settings(self):
        y = simpledialog.askinteger(
            "Settings",
            "What Year Level is this?\n(3, 4, 5, or 6)",
            minvalue=3,
            maxvalue=6,
            parent=self.root
        )
        if not y:
            return False
        self.year_level = y

        q = simpledialog.askinteger(
            "Settings",
            "How many questions do you want?",
            minvalue=5,
            maxvalue=50,
            initialvalue=10,
            parent=self.root
        )
        if not q:
            return False
        self.total_questions = q
        return True

    def _configure_styles(self):
        style = ttk.Style()
        style.theme_use('clam')

        style.configure(
            'TButton',
            font=FONT_BTN,
            borderwidth=0,
            relief="flat",
            padding=[15, 10],
            focusthickness=3,
            focuscolor=C_GLOW
        )
        style.map('TButton', background=[('active', C_ACCENT_BTN)])

        style.configure('Skip.TButton', background=C_SKIP_BTN, foreground='white')
        style.map('Skip.TButton', background=[('active', '#8EACBF')])

        style.configure(
            "Basket.Horizontal.TProgressbar",
            background=C_BASKET_FILL,
            troughcolor=C_BASKET_TROUGH,
            borderwidth=0,
            thickness=20,
            relief='flat'
        )

    def _build_gui(self):
        # Confetti canvas
        self.confetti_canvas = tk.Canvas(
            self.root,
            bg=C_BG_MAIN,
            highlightthickness=0,
            bd=0
        )
        self.confetti_canvas.place(x=0, y=0, relwidth=1, relheight=1)
        self.confetti = ConfettiSystem(self.confetti_canvas)

        # Header
        header_frame = tk.Frame(self.root, bg=C_HEADER, height=80)
        header_frame.pack(fill="x", side="top")

        tk.Label(
            header_frame,
            text="Lewis' Learning Playground ✨",
            bg=C_HEADER,
            fg=C_TEXT,
            font=FONT_TITLE
        ).pack(side="left", padx=20, pady=10)

        self.lbl_timer = tk.Label(
            header_frame,
            text="⏱ 00:00",
            bg=C_HEADER,
            fg=C_PURPLE_ACCENT,
            font=("Baloo Bhai 2", 20, "bold")
        )
        self.lbl_timer.pack(side="right", padx=20, pady=10)

        # Stats panel
        stats_panel = tk.Frame(self.root, bg=C_BG_MAIN, pady=10)
        stats_panel.pack(fill="x", pady=(10, 20))

        # Left stats
        left_stats = tk.Frame(stats_panel, bg=C_BG_MAIN)
        left_stats.pack(side="left", padx=40)

        self.lbl_stars = tk.Label(
            left_stats,
            text=f"⭐ 0 / {self.total_questions}",
            bg=C_BG_MAIN,
            fg=C_PURPLE_ACCENT,
            font=FONT_NORMAL
        )
        self.lbl_stars.pack(anchor="w")

        self.lbl_question_counter = tk.Label(
            left_stats,
            text=f"Question 1 of {self.total_questions}",
            bg=C_BG_MAIN,
            fg=C_TEXT,
            font=FONT_NORMAL
        )
        self.lbl_question_counter.pack(anchor="w", pady=(2, 6))

        # Star strip
        self.star_strip = tk.Frame(left_stats, bg=C_BG_MAIN)
        self.star_strip.pack(anchor="w")

        self.star_labels = []
        for _ in range(self.total_questions):
            lbl = tk.Label(
                self.star_strip,
                text="☆",
                bg=C_BG_MAIN,
                fg=C_PURPLE_ACCENT,
                font=("Baloo Bhai 2", 18, "bold")
            )
            lbl.pack(side="left", padx=2)
            self.star_labels.append(lbl)

        # Right progress
        basket_frame = tk.Frame(stats_panel, bg=C_BG_MAIN)
        basket_frame.pack(side="right", padx=40)

        self.lbl_basket_label = tk.Label(
            basket_frame,
            text=f"🧺 Progress: 0 / {self.total_questions}",
            bg=C_BG_MAIN,
            fg=C_PURPLE_ACCENT,
            font=FONT_NORMAL
        )
        self.lbl_basket_label.pack(side="top", pady=2)

        self.progress = ttk.Progressbar(
            basket_frame,
            style="Basket.Horizontal.TProgressbar",
            length=220,
            mode='determinate',
            maximum=self.total_questions
        )
        self.progress.pack(side="bottom", padx=5)

        # Card
        self.card = tk.Frame(
            self.root,
            bg=C_CARD,
            bd=5,
            relief="raised",
            highlightbackground=C_PURPLE_ACCENT,
            highlightthickness=4,
            padx=30,
            pady=30,
            cursor="hand2"
        )
        self.card.place(
            relx=self.card_default_relx,
            rely=self.card_default_rely,
            anchor="center",
            relwidth=0.7,
            relheight=0.55
        )

        self.lbl_q_text = tk.Label(
            self.card,
            text="Ready?",
            bg=C_CARD,
            fg=C_TEXT,
            font=FONT_Q,
            wraplength=500,
            justify="center"
        )
        self.lbl_q_text.pack(pady=(20, 15), padx=10, fill="both", expand=True)

        # Options frame 2x2
        self.options_frame = tk.Frame(self.card, bg=C_CARD)
        self.options_frame.pack(pady=(5, 10), fill="both", expand=False)

        self.option_buttons = []
        idx = 0
        for r in range(2):
            for c in range(2):
                btn = tk.Button(
                    self.options_frame,
                    text="---",
                    font=FONT_BTN,
                    bg="#F0F0F0",
                    fg=C_TEXT,
                    width=12,
                    relief="raised",
                    bd=2,
                    activebackground=C_ACCENT_BTN,
                    activeforeground=C_TEXT,
                    cursor="hand2",
                    command=lambda i=idx: self.select_option(i)
                )
                btn.grid(row=r, column=c, padx=10, pady=8, sticky="nsew")
                self.option_buttons.append(btn)
                idx += 1

        for i in range(2):
            self.options_frame.grid_rowconfigure(i, weight=1)
            self.options_frame.grid_columnconfigure(i, weight=1)

        # Feedback
        self.lbl_feedback = tk.Label(
            self.card,
            text="Tap the correct answer!",
            bg=C_CARD,
            fg="#A9A9A9",
            font=FONT_NORMAL
        )
        self.lbl_feedback.pack(pady=(10, 15))

        # Bottom button frame (only skip here)
        self.btn_frame = tk.Frame(self.card, bg=C_CARD)
        self.btn_frame.pack(pady=(5, 0))

        self.btn_skip = ttk.Button(
            self.btn_frame,
            text="SKIP QUESTION ⏭️",
            style='Skip.TButton',
            command=self.skip_question
        )
        self.btn_skip.pack(side="left", padx=15)

    # --------------- helpers ---------------
    def flash_color(self, element, color, original_color):
        element.config(bg=color)
        self.root.after(150, lambda: element.config(bg=original_color))

    def update_star_strip(self):
        for i, lbl in enumerate(self.star_labels):
            if i < self.stars:
                lbl.config(text="⭐", fg=C_ACCENT_BTN)
            else:
                lbl.config(text="☆", fg=C_PURPLE_ACCENT)

        if 0 <= self.q_index < len(self.star_labels):
            if self.q_index >= self.stars:
                self.star_labels[self.q_index].config(fg="#FF8C00")

        self.progress['value'] = self.q_index  # progress by questions attempted
        self.lbl_basket_label.config(
            text=f"🧺 Progress: {self.q_index} / {self.total_questions}"
        )

        self.lbl_stars.config(
            text=f"⭐ {self.stars} / {self.total_questions}"
        )

    def star_animation(self):
        self.flash_color(self.lbl_stars, C_ACCENT_BTN, C_BG_MAIN)
        self.update_star_strip()

    def show_correct_screen_flash(self, duration=900):
        # disable buttons
        for btn in self.option_buttons:
            btn.config(state="disabled")
        self.btn_skip.config(state="disabled")

        self.lbl_feedback.config(
            text="🎆 Correct! Great job! 🎆",
            fg=C_PURPLE_ACCENT,
            bg=C_CARD,
            font=("Baloo Bhai 2", 20, "bold")
        )

        width = self.confetti_canvas.winfo_width() or 900
        height = self.confetti_canvas.winfo_height() or 700
        cx = width // 2
        cy = height // 3
        self.confetti.explode(cx, cy)

        def go_next():
            self.lbl_feedback.config(
                text="Tap the correct answer!",
                fg="#A9A9A9",
                bg=C_CARD,
                font=FONT_NORMAL
            )
            self.btn_skip.config(state="normal")
            self.next_step()

        self.root.after(duration, go_next)

    # --------------- game flow ---------------
    def _start_game(self):
        self.update_timer()
        self.load_question()

    def update_timer(self):
        if self.timer_running:
            elapsed = int(time.time() - self.start_time)
            mins, secs = divmod(elapsed, 60)
            self.lbl_timer.config(text=f"⏱ {mins:02}:{secs:02}")
            self.root.after(1000, self.update_timer)

    def load_question(self):
        if self.q_index >= self.total_questions:
            self.finish_game()
            return

        q_txt, ans = MathGenerator.generate(self.year_level)
        self.current_ans = ans

        self.lbl_question_counter.config(
            text=f"Question {self.q_index + 1} of {self.total_questions}"
        )
        self.lbl_q_text.config(text=f"{q_txt} = ?", fg=C_TEXT)

        opts = MathGenerator.generate_options(ans)
        self.current_opts = opts

        self.lbl_feedback.config(
            text="Tap the correct answer!",
            fg="#A9A9A9",
            bg=C_CARD,
            font=FONT_NORMAL
        )

        for i, btn in enumerate(self.option_buttons):
            btn.config(
                text=str(opts[i]),
                state="normal",
                bg="#F0F0F0"
            )

        self.update_star_strip()

    def skip_question(self):
        self.q_index += 1
        self.load_question()

    def select_option(self, idx):
        if idx < 0 or idx >= len(self.current_opts):
            return
        if self.option_buttons[idx]["state"] == "disabled":
            return

        is_correct = (self.current_opts[idx] == self.current_ans)
        self.handle_answer(is_correct, idx)

    def handle_answer(self, is_correct, idx):
        if is_correct:
            self.stars += 1
            self.option_buttons[idx].config(bg=C_SUCCESS)
            self.star_animation()
            self.show_correct_screen_flash()
        else:
            self.mistakes += 1
            self.option_buttons[idx].config(bg=C_ERROR)
            # highlight correct
            try:
                c_idx = self.current_opts.index(self.current_ans)
                self.option_buttons[c_idx].config(bg=C_SUCCESS)
            except ValueError:
                pass

            self.lbl_feedback.config(
                text="❌ Not quite. Keep going!",
                fg=C_ERROR,
                bg=C_CARD,
                font=FONT_NORMAL
            )

            for btn in self.option_buttons:
                btn.config(state="disabled")
            self.btn_skip.config(state="disabled")

            self.root.after(1200, self.next_step)

    def next_step(self):
        self.q_index += 1
        self.load_question()

    def finish_game(self):
        self.timer_running = False
        self.options_frame.pack_forget()
        self.btn_frame.pack_forget()

        self.lbl_q_text.config(text="ALL DONE! 🏆", fg=C_PURPLE_ACCENT)

        final_time = self.lbl_timer.cget("text")
        summary = f"You got {self.stars} correct out of {self.total_questions}.\nTime: {final_time}"

        self.lbl_feedback.config(
            text=summary,
            fg=C_TEXT,
            bg=C_CARD,
            font=("Baloo Bhai 2", 20, "bold")
        )

        # final confetti
        width = self.confetti_canvas.winfo_width() or 900
        height = self.confetti_canvas.winfo_height() or 700
        cx = width // 2
        cy = height // 2
        self.confetti.explode(cx, cy)


def main():
    root = tk.Tk()
    app = LewisMathApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
