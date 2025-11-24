import tkinter as tk
from tkinter import messagebox, ttk, simpledialog
from PIL import Image, ImageTk
import time
import os
import random

# ===========================
#   CONFIG – YEAR LEVEL DEFAULT
# ===========================
# Default year (Australian curriculum flavour)
DEFAULT_YEAR_LEVEL = 3

# -----------------------------
# 🎨 MODERN PLAYFUL PALETTE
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
FONT_INPUT = ("Arial", 26, "bold")  # kept in case you add text entry later
FONT_BTN = ("Baloo Bhai 2", 16, "bold")
FONT_NORMAL = ("Baloo Bhai 2", 14)

# Background image (optional)
BG_IMAGE_PATH = "cartoon_bg.png"


# -----------------------------
#  MATH QUESTION GENERATION
# -----------------------------
def is_clean_math_question(question_str):
    """
    Checks if a generated question string is plain text math, rejecting
    strings containing complex LaTeX or code symbols.
    """
    complex_chars = ['\\', '{', '}', '^', '_', 'sqrt', 'cdot', 'frac', 'pi']
    return not any(ch in question_str for ch in complex_chars)


def get_question_types_for_year(year):
    """
    Decide which kinds of questions are allowed for a given year.
    """
    if year == 3:
        # Core number facts & simple written strategies
        return ["add", "sub", "mul_2x1", "div_exact"]

    if year == 4:
        # Extend to bigger numbers, some 2×2, simple multi-step, simple fractions
        return [
            "add", "sub", "mul_2x1", "div_exact",
            "mul_2x2", "two_step_add_sub", "fraction_of_number"
        ]

    if year == 5:
        # Add more multi-step, decimals, more fractions
        return [
            "add", "sub", "mul_2x1", "div_exact",
            "mul_2x2", "two_step_add_sub", "two_step_mul_first",
            "fraction_of_number", "decimal_add", "decimal_sub"
        ]

    # Year 6 – same families but with richer ranges & fractions
    return [
        "add", "sub", "mul_2x1", "div_exact",
        "mul_2x2", "two_step_add_sub", "two_step_mul_first",
        "fraction_of_number", "decimal_add", "decimal_sub"
    ]


class MathQuestionGenerator:
    """
    Encapsulates all math question generation for a given year level.
    """

    def __init__(self, year_level):
        # Safety clamp for year level
        if year_level not in (3, 4, 5, 6):
            year_level = 4
        self.year_level = year_level
        self.question_types = get_question_types_for_year(year_level)

    def generate_one(self):
        """
        Generate a single question aligned to the configured year level.
        Returns (question_str, answer_str).
        """
        q_type = random.choice(self.question_types)
        year = self.year_level

        # --------------------
        # ADDITION
        # --------------------
        if q_type == "add":
            if year == 3:
                a = random.randint(10, 99)
                b = random.randint(10, 99)
            elif year == 4:
                a = random.randint(100, 999)
                b = random.randint(100, 999)
            elif year == 5:
                a = random.randint(100, 999)
                b = random.randint(100, 999)
            else:  # YEAR 6
                a = random.randint(200, 999)
                b = random.randint(200, 999)
            return f"{a} + {b}", str(a + b)

        # --------------------
        # SUBTRACTION
        # --------------------
        if q_type == "sub":
            if year == 3:
                a = random.randint(20, 99)
                b = random.randint(10, a)
            elif year == 4:
                a = random.randint(200, 999)
                b = random.randint(100, a)
            elif year == 5:
                a = random.randint(200, 999)
                b = random.randint(100, a)
            else:  # YEAR 6
                a = random.randint(300, 999)
                b = random.randint(100, a)
            return f"{a} - {b}", str(a - b)

        # --------------------
        # 2-digit × 1-digit
        # --------------------
        if q_type == "mul_2x1":
            if year == 3:
                a = random.randint(10, 30)
                b = random.randint(2, 9)
            elif year == 4:
                a = random.randint(10, 50)
                b = random.randint(2, 9)
            else:  # Y5–6
                a = random.randint(10, 99)
                b = random.randint(2, 9)
            return f"{a} × {b}", str(a * b)

        # --------------------
        # 2-digit × 2-digit
        # --------------------
        if q_type == "mul_2x2":
            if year == 4:
                a = random.randint(10, 20)
                b = random.randint(10, 20)
            elif year == 5:
                a = random.randint(10, 30)
                b = random.randint(10, 30)
            else:  # YEAR 6
                a = random.randint(12, 50)
                b = random.randint(12, 50)
            return f"{a} × {b}", str(a * b)

        # --------------------
        # DIVISION (exact)
        # --------------------
        if q_type == "div_exact":
            if year == 3:
                divisor = random.randint(2, 9)
                quotient = random.randint(2, 10)
            elif year == 4:
                divisor = random.randint(2, 12)
                quotient = random.randint(2, 15)
            else:  # Y5–6
                divisor = random.randint(2, 12)
                quotient = random.randint(2, 20)
            dividend = divisor * quotient
            return f"{dividend} ÷ {divisor}", str(quotient)

        # --------------------
        # TWO-STEP: a + b - c
        # --------------------
        if q_type == "two_step_add_sub":
            if year == 4:
                a = random.randint(20, 100)
                b = random.randint(20, 100)
                c = random.randint(10, 50)
            elif year == 5:
                a = random.randint(50, 200)
                b = random.randint(50, 200)
                c = random.randint(20, 80)
            else:  # YEAR 6
                a = random.randint(100, 300)
                b = random.randint(100, 300)
                c = random.randint(30, 120)

            ans = a + b - c
            if ans < 0:
                a, b = b, a
                ans = a + b - c
            expr = f"{a} + {b} - {c}"
            return expr, str(ans)

        # ------------------------------
        # TWO-STEP: (a + b) × c
        # ------------------------------
        if q_type == "two_step_mul_first":
            if year == 5:
                a = random.randint(5, 30)
                b = random.randint(5, 30)
                c = random.randint(2, 9)
            else:  # YEAR 6 – slightly bigger
                a = random.randint(10, 40)
                b = random.randint(10, 40)
                c = random.randint(2, 12)
            expr = f"({a} + {b}) × {c}"
            ans = (a + b) * c
            return expr, str(ans)

        # --------------------
        # DECIMALS
        # --------------------
        if q_type in ("decimal_add", "decimal_sub"):
            if year == 5:
                # 1 decimal place
                a = random.randint(10, 200) / 10
                b = random.randint(10, 200) / 10
                dp = 1
            else:  # YEAR 6 – sometimes 1dp, sometimes 2dp
                if random.random() < 0.5:
                    a = random.randint(10, 200) / 10
                    b = random.randint(10, 200) / 10
                    dp = 1
                else:
                    a = random.randint(100, 2000) / 100
                    b = random.randint(100, 2000) / 100
                    dp = 2

            if q_type == "decimal_add":
                ans = round(a + b, dp)
                return f"{a:.{dp}f} + {b:.{dp}f}", f"{ans:.{dp}f}"
            else:
                if b > a:
                    a, b = b, a
                ans = round(a - b, dp)
                return f"{a:.{dp}f} - {b:.{dp}f}", f"{ans:.{dp}f}"

        # --------------------
        # FRACTION OF A NUMBER
        # --------------------
        if q_type == "fraction_of_number":
            if year == 4:
                # simple halves and quarters
                choices = [(1, 2), (1, 4)]
            elif year == 5:
                choices = [(1, 2), (1, 4), (3, 4), (1, 3)]
            else:  # YEAR 6
                choices = [(1, 2), (1, 4), (3, 4), (1, 3), (2, 3)]

            num, den = random.choice(choices)
            multiple = random.randint(2, 12)
            whole = den * multiple
            ans = whole * num / den
            return f"{num}/{den} of {whole}", str(int(ans))

        # Fallback
        return "1 + 1", "2"

    def generate_many(self, amount=30):
        """
        Generate multiple questions aligned with year level.
        """
        questions = []
        while len(questions) < amount:
            problem_str, solution = self.generate_one()
            if is_clean_math_question(problem_str):
                questions.append((problem_str, str(solution)))
        return questions


def generate_math_questions(amount=30, year_level=DEFAULT_YEAR_LEVEL):
    """
    Convenience helper if you want to call the generator directly.
    """
    gen = MathQuestionGenerator(year_level)
    return gen.generate_many(amount)


# ===========================
#   💥 CONFETTI / FIREWORKS SYSTEM
# ===========================
class ConfettiSystem:
    """
    Simple confetti-style firework animation drawn on a Tkinter Canvas.
    """

    def __init__(self, canvas):
        self.canvas = canvas
        self.particles = []
        self.running = False

    def explode(self, x, y):
        """
        Spawn a burst of small colored particles at (x, y).
        """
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


# -----------------------------
#        APPLICATION CLASS
# -----------------------------
class KidMathApp:
    def __init__(self, root, generator, questions):
        self.root = root
        self.root.title("Lewis' Learning Playground 🚀")
        self.root.geometry("900x700")
        self.root.configure(bg=C_BG_MAIN)

        # --- Game Variables ---
        self.generator = generator             # MathQuestionGenerator instance
        self.questions = questions[:]          # main question list
        self.total_questions = len(questions)  # total for whole game
        self.mistakes_list = []
        self.q_index = 0
        self.stars = 0
        self.attempts_on_q = 0
        self.is_review = False
        self.start_time = time.time()
        self.timer_running = True
        self.flash_id = None

        self.star_labels = []
        self.card_default_relx = 0.5
        self.card_default_rely = 0.55

        # multiple-choice specific
        self.option_buttons = []
        self.current_ans = ""
        self.current_q_str = ""
        self.current_options = []
        self.correct_option_index = -1

        # Confetti canvas & system (for fireworks)
        self.confetti_canvas = None
        self.confetti = None

        self._configure_styles()
        self._build_gui()
        self._start_game()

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

        style.configure('Check.TButton', background=C_ACCENT_BTN, foreground=C_TEXT)
        style.map('Check.TButton', background=[('active', '#FFC300')])

        style.configure('Skip.TButton', background=C_SKIP_BTN, foreground='white')
        style.map('Skip.TButton', background=[('active', '#8EACBF')])

        style.configure('Next.TButton', background=C_SUCCESS, foreground='white')
        style.map('Next.TButton', background=[('active', '#7CB342')])

        style.configure(
            "Basket.Horizontal.TProgressbar",
            background=C_BASKET_FILL,
            troughcolor=C_BASKET_TROUGH,
            borderwidth=0,
            thickness=20,
            relief='flat'
        )

    def _build_gui(self):
        # --- 0. BACKGROUND IMAGE (OPTIONAL) ---
        self.bg_image_label = None
        if os.path.exists(BG_IMAGE_PATH):
            try:
                original_image = Image.open(BG_IMAGE_PATH)
                resized_image = original_image.resize((900, 700), Image.LANCZOS)
                self.tk_bg_image = ImageTk.PhotoImage(resized_image)

                self.bg_image_label = tk.Label(self.root, image=self.tk_bg_image)
                self.bg_image_label.place(x=0, y=0, relwidth=1, relheight=1)
            except Exception:
                pass

        # --- 0.5 CONFETTI CANVAS (behind UI) ---
        self.confetti_canvas = tk.Canvas(
            self.root,
            bg=C_BG_MAIN,
            highlightthickness=0,
            bd=0
        )
        self.confetti_canvas.place(x=0, y=0, relwidth=1, relheight=1)
        self.confetti = ConfettiSystem(self.confetti_canvas)

        # --- 1. TOP BANNER (Header & Timer) ---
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

        # --- 2. STATS & PROGRESS PANEL ---
        stats_panel = tk.Frame(self.root, bg=C_BG_MAIN, pady=10)
        stats_panel.pack(fill="x", pady=(10, 20))

        # LEFT: Stars & Question counter + STAR STRIP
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

        # RIGHT: Basket Progress Bar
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

        # --- 3. CENTRAL CARD ---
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

        # Question Text
        self.lbl_q_text = tk.Label(
            self.card,
            text="Ready for some Math?!",
            bg=C_CARD,
            fg=C_TEXT,
            font=FONT_Q,
            wraplength=500,
            justify="center"
        )
        self.lbl_q_text.pack(pady=(20, 15), padx=10, fill="both", expand=True)

        # Multiple-choice options frame (2×2 grid)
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

        # Feedback Label
        self.lbl_feedback = tk.Label(
            self.card,
            text="Tap the correct answer!",
            bg=C_CARD,
            fg="#A9A9A9",
            font=FONT_NORMAL
        )
        self.lbl_feedback.pack(pady=(10, 15))

        # Buttons Frame within the card
        self.btn_frame = tk.Frame(self.card, bg=C_CARD)
        self.btn_frame.pack(pady=(5, 0))

        self.btn_action = ttk.Button(
            self.btn_frame,
            text="CHECK ANSWER ✨",
            style='Check.TButton',
            command=lambda: None  # not used directly now
        )
        self.btn_action.pack(side="left", padx=15)

        self.btn_skip = ttk.Button(
            self.btn_frame,
            text="SKIP QUESTION ⏭️",
            style='Skip.TButton',
            command=self.skip_question
        )
        self.btn_skip.pack(side="left", padx=15)

    # -----------------------------
    #      INTERACTIVITY HELPERS
    # -----------------------------
    def flash_color(self, element, color, original_color):
        """
        Small, local flash (used on feedback or star label), not full screen.
        """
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

        self.progress['value'] = self.stars
        self.lbl_basket_label.config(
            text=f"🧺 Progress: {self.stars} / {self.total_questions}"
        )

    def star_animation(self):
        self.lbl_stars.config(
            text=f"⭐ {self.stars} / {self.total_questions}"
        )
        # Gentle flash just on the star label (not the whole screen)
        self.flash_color(self.lbl_stars, C_ACCENT_BTN, C_BG_MAIN)
        self.update_star_strip()

    # -----------------------------
    #  CORRECT ANSWER CELEBRATION
    # -----------------------------
    def show_correct_screen_flash(self, duration=900):
        """
        After a correct answer:
        - No shaking
        - No green screen flash
        - Simple confetti/firework animation in the background
          plus a short 'Correct!' message.
        """

        # Disable inputs during this short celebration
        for btn in self.option_buttons:
            btn.config(state="disabled")
        self.btn_action.config(state="disabled")
        self.btn_skip.config(state="disabled")

        # Show message in feedback
        self.lbl_feedback.config(
            text="🎆 Correct! Great job! 🎆",
            fg=C_PURPLE_ACCENT,
            bg=C_CARD,
            font=("Baloo Bhai 2", 20, "bold")
        )

        # Trigger confetti roughly in the centre of the window
        width = self.confetti_canvas.winfo_width() or 900
        height = self.confetti_canvas.winfo_height() or 700
        cx = width // 2
        cy = height // 3  # a bit above the card
        self.confetti.explode(cx, cy)

        def go_next():
            # Reset feedback text appearance
            self.lbl_feedback.config(
                text="Tap the correct answer!",
                fg="#A9A9A9",
                bg=C_CARD,
                font=FONT_NORMAL
            )
            self.btn_action.config(state="normal")
            self.btn_skip.config(state="normal")
            self.next_step()

        self.root.after(duration, go_next)

    # -----------------------------
    #   QUESTION & ANSWER LOGIC
    # -----------------------------
    def _start_game(self):
        self.update_timer()
        self.load_next_question()

    def update_timer(self):
        if self.timer_running:
            elapsed = int(time.time() - self.start_time)
            mins, secs = divmod(elapsed, 60)
            self.lbl_timer.config(text=f"⏱ {mins:02}:{secs:02}")
            self.root.after(1000, self.update_timer)

    def format_answer_display(self, ans_str):
        """
        Nice formatting for answers (e.g. '4.0' -> '4').
        """
        try:
            val = float(ans_str)
            if abs(val - int(round(val))) < 1e-9:
                return str(int(round(val)))
            else:
                return ans_str
        except ValueError:
            return ans_str

    def build_options_for_current_question(self):
        correct_display = self.format_answer_display(self.current_ans)

        # Try to treat answer as a number
        try:
            val = float(self.current_ans)
            is_decimal = ('.' in self.current_ans)
        except ValueError:
            val = None
            is_decimal = False

        options = [correct_display]
        used = {correct_display}

        if val is not None:
            if is_decimal:
                # determine decimal places
                parts = self.current_ans.split('.')
                dp = len(parts[1])
                step = 0.1 if dp == 1 else 0.01
                while len(options) < 4:
                    delta = random.randint(-5, 5) * step
                    if abs(delta) < 1e-9:
                        continue
                    cand_val = val + delta
                    if cand_val < 0:
                        continue
                    cand_str = f"{cand_val:.{dp}f}"
                    cand_disp = self.format_answer_display(cand_str)
                    if cand_disp not in used:
                        options.append(cand_disp)
                        used.add(cand_disp)
            else:
                correct_int = int(round(val))
                while len(options) < 4:
                    delta = random.randint(-10, 10)
                    if delta == 0:
                        continue
                    cand = correct_int + delta
                    if cand <= 0:
                        continue
                    cand_disp = str(cand)
                    if cand_disp not in used:
                        options.append(cand_disp)
                        used.add(cand_disp)
        else:
            # Fallback for non-numeric (shouldn't really happen here)
            while len(options) < 4:
                cand_disp = correct_display + random.choice([" + 1", " - 1", " (oops)", " (?)"])
                if cand_disp not in used:
                    options.append(cand_disp)
                    used.add(cand_disp)

        random.shuffle(options)
        self.current_options = options
        self.correct_option_index = options.index(correct_display)

        for i, btn in enumerate(self.option_buttons):
            if i < len(options):
                btn.config(text=options[i], state="normal", bg="#F0F0F0")
            else:
                btn.config(text="", state="disabled", bg=C_CARD)

    def load_next_question(self):
        if self.flash_id:
            self.root.after_cancel(self.flash_id)
            self.flash_id = None
        self.lbl_feedback.config(bg=C_CARD)

        if self.q_index >= len(self.questions):
            self.finish_game()
            return

        q_text, ans = self.questions[self.q_index]
        self.current_ans = ans
        self.current_q_str = q_text
        self.attempts_on_q = 0

        self.lbl_q_text.config(text=q_text, fg=C_TEXT)
        self.lbl_question_counter.config(
            text=f"Question {self.q_index + 1} of {self.total_questions}"
        )

        self.lbl_feedback.config(
            text="Tap the correct answer!",
            fg="#A9A9A9",
            bg=C_CARD,
            font=FONT_NORMAL
        )

        self.btn_action.config(
            text="CHECK ANSWER ✨",
            style='Check.TButton',
            command=lambda: None
        )

        self.progress['maximum'] = self.total_questions
        self.update_star_strip()
        self.build_options_for_current_question()

    def skip_question(self):
        self.q_index += 1
        self.load_next_question()

    def select_option(self, idx):
        if idx < 0 or idx >= len(self.current_options):
            return
        if self.option_buttons[idx]['state'] == "disabled":
            return

        is_correct = (idx == self.correct_option_index)
        self.handle_answer(is_correct, idx)

    def handle_answer(self, is_correct, idx):
        display_correct = self.format_answer_display(self.current_ans)

        if is_correct:
            self.stars += 1
            # No screen shake, no green flash
            self.star_animation()

            for btn in self.option_buttons:
                btn.config(state="disabled")
            self.option_buttons[idx].config(bg=C_SUCCESS)

            # Confetti + short celebration
            self.show_correct_screen_flash()
        else:
            if self.attempts_on_q == 0:
                self.attempts_on_q += 1
                self.lbl_feedback.config(
                    text="🤔 THINK AGAIN! Tap another answer!",
                    fg=C_TEXT,
                    bg=C_WARN
                )
                # Keep this small, local highlight (not full-screen)
                self.flash_color(self.card, C_WARN, C_CARD)
                self.flash_feedback_label()
                self.option_buttons[idx].config(bg=C_ERROR)
            else:
                self.mistakes_list.append((self.current_q_str, self.current_ans))
                self.lbl_feedback.config(
                    text=f"❌ The answer was {display_correct}",
                    fg=C_ERROR,
                    bg=C_CARD
                )
                for i, btn in enumerate(self.option_buttons):
                    btn.config(state="disabled")
                    if i == self.correct_option_index:
                        btn.config(bg=C_SUCCESS)
                self.flash_color(self.card, C_ERROR, C_CARD)

                self.btn_action.config(
                    text="NEXT QUESTION ➡",
                    style='Next.TButton',
                    command=self.next_step
                )
                self.btn_action.focus_set()

    def flash_feedback_label(self):
        current_bg = self.lbl_feedback.cget("bg")
        next_bg = C_WARN if current_bg == C_CARD else C_CARD
        self.lbl_feedback.config(bg=next_bg)
        self.flash_id = self.root.after(300, self.flash_feedback_label)

    def next_step(self):
        self.q_index += 1
        self.load_next_question()

    def restart_with_new_questions(self):
        """
        Regenerate a fresh set of questions (same amount),
        reset all progress, and start again.
        """
        # Generate NEW questions (randomised) using the same generator
        new_data = self.generator.generate_many(amount=self.total_questions)
        if not new_data:
            messagebox.showerror("Error", "Could not generate math questions.")
            return

        # Reset core state
        self.questions = new_data
        self.mistakes_list = []
        self.q_index = 0
        self.stars = 0
        self.attempts_on_q = 0
        self.is_review = False

        # Reset timer
        self.timer_running = True
        self.start_time = time.time()
        self.lbl_timer.config(text="⏱ 00:00")
        self.update_timer()

        # Reset stats labels
        self.lbl_stars.config(text=f"⭐ {self.stars} / {self.total_questions}")
        self.lbl_question_counter.config(
            text=f"Question 1 of {self.total_questions}"
        )
        self.lbl_basket_label.config(
            text=f"🧺 Progress: 0 / {self.total_questions}"
        )

        # Reset progress bar
        self.progress['value'] = 0
        self.progress['maximum'] = self.total_questions

        # Rebuild star strip (ensure fresh ☆)
        for lbl in self.star_labels:
            lbl.destroy()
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

        # Ensure options frame is visible again
        if not self.options_frame.winfo_ismapped():
            self.options_frame.pack(pady=(5, 10), fill="both", expand=False)

        # Reset buttons
        if not self.btn_skip.winfo_ismapped():
            self.btn_skip.pack(side="left", padx=15)

        self.btn_skip.config(
            text="SKIP QUESTION ⏭️",
            style='Skip.TButton',
            command=self.skip_question
        )

        self.btn_action.config(
            text="CHECK ANSWER ✨",
            style='Check.TButton',
            command=lambda: None
        )

        # Reset feedback & question text styles
        self.lbl_q_text.config(fg=C_TEXT)
        self.lbl_feedback.config(
            text="Tap the correct answer!",
            fg="#A9A9A9",
            bg=C_CARD,
            font=FONT_NORMAL
        )

        # Re-enable option buttons
        for btn in self.option_buttons:
            btn.config(state="normal", bg="#F0F0F0")

        # Load first of the new questions
        self.load_next_question()

    def finish_game(self):
        if self.flash_id:
            self.root.after_cancel(self.flash_id)
            self.flash_id = None
            self.lbl_feedback.config(bg=C_CARD)
            self.card.config(bg=C_CARD)

        if self.mistakes_list and not self.is_review:
            messagebox.showinfo(
                "Review Time! 🧠",
                "Great job! Now let's fix the ones we missed."
            )
            self.questions = self.mistakes_list[:]
            self.mistakes_list = []
            self.q_index = 0
            self.is_review = True
            self.load_next_question()
        else:
            # Final end of all questions (including review)
            self.timer_running = False
            self.lbl_q_text.config(text="YOU DID IT! 🏆", fg=C_PURPLE_ACCENT)

            # Hide options frame, keep card as summary
            self.options_frame.pack_forget()

            final_time = self.lbl_timer.cget("text")
            self.lbl_feedback.config(
                text=f"You earned {self.stars} Stars! ⭐\nTime: {final_time}",
                font=("Baloo Bhai 2", 24, "bold"),
                fg=C_TEXT,
                bg=C_CARD
            )
            self.progress['value'] = self.progress['maximum']
            self.update_star_strip()

            # On the final summary page, turn the main button into "Play Again"
            self.btn_action.config(
                text="PLAY AGAIN 🔁",
                style='Check.TButton',
                command=self.restart_with_new_questions
            )

            # Hide the skip button on the final screen
            if self.btn_skip.winfo_ismapped():
                self.btn_skip.pack_forget()


# -----------------------------
#           MAIN
# -----------------------------
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()

    # Ask user for year level
    year_level = simpledialog.askinteger(
        "Year Level",
        "Enter year level (3–6):",
        parent=root,
        minvalue=3,
        maxvalue=6
    )
    if year_level is None:
        year_level = DEFAULT_YEAR_LEVEL

    # Safety clamp
    if year_level not in (3, 4, 5, 6):
        year_level = 4

    # Ask user how many questions they want
    num_questions = simpledialog.askinteger(
        "Number of Questions",
        "How many questions would you like?",
        parent=root,
        minvalue=1,
        maxvalue=100
    )

    if num_questions is None:
        # User cancelled – just close the app
        root.destroy()
    else:
        generator = MathQuestionGenerator(year_level)
        data = generator.generate_many(amount=num_questions)

        if data:
            root.deiconify()
            app = KidMathApp(root, generator, data)
            root.mainloop()
        else:
            messagebox.showerror("Error", "Could not generate math questions.")
            root.destroy()
