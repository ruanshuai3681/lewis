import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk
from docx import Document
import time
import re
import random

# ===========================
#   CONFIG – YEAR LEVEL DEFAULT (not used here, but kept for consistency)
# ===========================
DEFAULT_YEAR_LEVEL = 3

# -----------------------------
# 🎨 MODERN PLAYFUL PALETTE (same as main UI)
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

# 🔤 FUN FONTS (same)
FONT_TITLE = ("Baloo Bhai 2", 30, "bold")
FONT_Q = ("Baloo Bhai 2", 28, "bold")
FONT_INPUT = ("Arial", 30, "bold")
FONT_BTN = ("Baloo Bhai 2", 16, "bold")
FONT_NORMAL = ("Baloo Bhai 2", 14)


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


# ===========================
#        APPLICATION CLASS
# ===========================
class KidMathApp:
    def __init__(self, root, questions):
        self.root = root
        self.root.title("Lewis' Learning Playground 🚀")
        self.root.geometry("900x700")
        self.root.configure(bg=C_BG_MAIN)

        # --- Game Variables ---
        self.questions = questions[:]           # list of (question_text, numeric_answer)
        self.total_questions = len(questions)
        self.mistakes_list = []                # for review round
        self.q_index = 0
        self.stars = 0                         # Stars earned (correct answers)
        self.attempts_on_q = 0
        self.is_review = False
        self.start_time = time.time()
        self.timer_running = True

        self.card_default_relx = 0.5
        self.card_default_rely = 0.55

        self.star_labels = []

        # Confetti background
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
        # --- Background Confetti Canvas ---
        self.confetti_canvas = tk.Canvas(
            self.root,
            bg=C_BG_MAIN,
            highlightthickness=0,
            bd=0
        )
        self.confetti_canvas.place(x=0, y=0, relwidth=1, relheight=1)
        # no .lower() here – it's created first, so it's already behind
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
            text="Ready?",
            bg=C_CARD,
            fg=C_TEXT,
            font=FONT_Q,
            wraplength=500,
            justify="center"
        )
        self.lbl_q_text.pack(pady=(20, 20))

        # Input Box
        self.entry = tk.Entry(
            self.card,
            font=FONT_INPUT,
            justify="center",
            bg="#F0F0F0",
            fg=C_TEXT,
            width=6,
            bd=2,
            relief="solid"
        )
        self.entry.pack(pady=10, ipady=10)
        self.entry.bind('<Return>', lambda e: self.check_answer())

        # Feedback Label
        self.lbl_feedback = tk.Label(
            self.card,
            text="Type the number and hit ENTER!",
            bg=C_CARD,
            fg="#95A5A6",
            font=FONT_NORMAL
        )
        self.lbl_feedback.pack(pady=20)

        # Button Frame
        self.btn_frame = tk.Frame(self.card, bg=C_CARD)
        self.btn_frame.pack(pady=10)

        # Action Button
        self.btn_action = ttk.Button(
            self.btn_frame,
            text="CHECK ANSWER ✨",
            style='Check.TButton',
            command=self.check_answer
        )
        self.btn_action.pack(side="left", padx=10)

    # -----------------------------
    #      UTILS & EFFECTS
    # -----------------------------
    def flash_color(self, element, color, original_color):
        """
        Small, local flash (used on card/labels), not full screen.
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
        self.entry.config(state="disabled")
        self.btn_action.config(state="disabled")

        # Show message in feedback
        self.lbl_feedback.config(
            text="🎆 Correct! Great job! 🎆",
            fg=C_PURPLE_ACCENT,
            bg=C_CARD,
            font=("Baloo Bhai 2", 20, "bold")
        )

        # Trigger confetti roughly in the centre/top
        width = self.confetti_canvas.winfo_width() or 900
        height = self.confetti_canvas.winfo_height() or 700
        cx = width // 2
        cy = height // 3
        self.confetti.explode(cx, cy)

        def go_next():
            # Reset feedback text appearance
            self.lbl_feedback.config(
                text="Type the number and hit ENTER!",
                fg="#95A5A6",
                bg=C_CARD,
                font=FONT_NORMAL
            )
            self.entry.config(state="normal")
            self.entry.delete(0, tk.END)
            self.btn_action.config(state="normal")
            self.next_step()

        self.root.after(duration, go_next)

    # -----------------------------
    #   GAME FLOW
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

    def load_next_question(self):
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

        self.entry.config(bg="#F0F0F0", state="normal")
        self.entry.delete(0, tk.END)
        self.entry.focus_set()

        self.lbl_feedback.config(
            text="Type the number and hit ENTER!",
            fg="#95A5A6",
            bg=C_CARD,
            font=FONT_NORMAL
        )

        self.btn_action.config(
            text="CHECK ANSWER ✨",
            style='Check.TButton',
            command=self.check_answer
        )

        self.update_star_strip()

    # -----------------------------
    #   SMART NUMBER PARSING
    # -----------------------------
    def parse_number(self, raw_input):
        """
        Extract a number from the user's input.
        Supports integers and decimals, ignores extra text.
        Returns (is_valid: bool, value: float | None).
        """
        s = raw_input.strip()
        match = re.search(r'[-+]?\d*\.?\d+', s)
        if not match:
            return False, None
        try:
            value = float(match.group())
            value = round(value, 5)
            return True, value
        except ValueError:
            return False, None

    def check_answer(self):
        user_raw = self.entry.get()

        user_ok, user_val = self.parse_number(user_raw)

        # Normalize current_ans (from docx) to float
        ans_ok, ans_val = self.parse_number(str(self.current_ans))

        if not user_ok:
            self.lbl_feedback.config(
                text="Oops! That's not a number 1️⃣2️⃣3️⃣",
                fg=C_ERROR
            )
            self.entry.config(bg="#FED7D7")  # pale red
            return

        is_correct = False
        if ans_ok:
            is_correct = abs(user_val - ans_val) < 1e-5
        else:
            # Fallback: string comparison
            is_correct = (user_raw.strip() == str(self.current_ans).strip())

        # Prepare a nicely formatted correct-answer display
        display_correct = str(self.current_ans)
        if ans_ok:
            display_correct = str(int(ans_val)) if ans_val.is_integer() else str(ans_val)

        if is_correct:
            # Correct!
            self.stars += 1
            self.star_animation()
            self.entry.config(bg="#C6F6D5")  # Pale Green

            # Confetti celebration + auto-next
            self.show_correct_screen_flash()
        else:
            # Wrong
            if self.attempts_on_q == 0:
                # First mistake - second chance
                self.attempts_on_q += 1
                self.lbl_feedback.config(
                    text="🤔 Hmmm, give it another try!",
                    fg=C_ACCENT_BTN
                )
                self.entry.config(bg="#FEEBC8")  # Pale Orange
                self.entry.delete(0, tk.END)
            else:
                # Second mistake - show answer, record mistake
                self.mistakes_list.append((self.current_q_str, self.current_ans))
                self.lbl_feedback.config(
                    text=f"❌ The answer was {display_correct}",
                    fg=C_ERROR
                )
                self.entry.config(bg="#FED7D7")  # Pale Red

                # Local flash on the card (not full screen)
                self.flash_color(self.card, C_ERROR, C_CARD)

                self.setup_next_button()

    def setup_next_button(self):
        # Clear and disable entry while waiting for NEXT
        self.entry.delete(0, tk.END)
        self.entry.config(state="disabled")
        self.btn_action.config(
            text="NEXT QUESTION ➡",
            style='Next.TButton',
            command=self.next_step
        )
        self.btn_action.focus_set()

    def next_step(self):
        self.q_index += 1
        self.load_next_question()

    def finish_game(self):
        # Check for mistakes review loop
        if self.mistakes_list and not self.is_review:
            messagebox.showinfo(
                "Review Time! 🧠",
                "Great job! Now let's fix the ones we missed!"
            )
            self.questions = self.mistakes_list[:]  # Copy mistakes
            self.mistakes_list = []
            self.q_index = 0
            self.is_review = True
            self.load_next_question()
        else:
            self.timer_running = False
            self.lbl_q_text.config(text="YOU DID IT! 🏆", fg=C_PURPLE_ACCENT)
            self.entry.pack_forget()
            self.btn_frame.pack_forget()

            final_time = self.lbl_timer.cget("text")
            self.lbl_feedback.config(
                text=f"You earned {self.stars} Stars! ⭐\nTime: {final_time}",
                font=("Baloo Bhai 2", 24, "bold"),
                fg=C_TEXT,
                bg=C_CARD
            )
            self.progress['value'] = self.progress['maximum']
            self.update_star_strip()

            # Small finishing confetti burst
            width = self.confetti_canvas.winfo_width() or 900
            height = self.confetti_canvas.winfo_height() or 700
            cx = width // 2
            cy = height // 2
            self.confetti.explode(cx, cy)


# --- 📂 FILE LOADER ---
def load_questions_from_docx(path):
    """
    Load questions from a .docx file.
    Expected format per paragraph:   something like "3 + 4 = 7"
    We turn that into ("3 + 4 = ?", 7)
    """
    try:
        doc = Document(path)
        qs = []
        for p in doc.paragraphs:
            if "=" in p.text:
                l, r = p.text.split("=", 1)
                left = l.strip()
                right = r.strip()
                try:
                    # Try to parse numeric answer (int or float)
                    val = float(right)
                    # Store as int if it's a whole number
                    if val.is_integer():
                        val = int(val)
                    qs.append((f"{left} = ?", val))
                except Exception:
                    # Skip non-numeric answers
                    pass
        return qs
    except Exception:
        return []


# -----------------------------
#           MAIN
# -----------------------------
if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()

    file_path = filedialog.askopenfilename(
        title="Select Math Worksheet",
        filetypes=[("Word", "*.docx")]
    )

    if file_path:
        data = load_questions_from_docx(file_path)
        if data:
            root.deiconify()
            app = KidMathApp(root, data)
            root.mainloop()
        else:
            messagebox.showerror("Uh oh!", "We couldn't find any math problems!")
            root.destroy()
    else:
        root.destroy()
