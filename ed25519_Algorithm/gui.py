import tkinter as tk
from tkinter import ttk
import random
from PIL import Image, ImageTk

from parameters import p, a, d, G, L
from apply_double_and_add_method import apply_double_and_add_method
from signeture import sign_message
from verification import verify_signature

BG = "#1E222A"
CARD = "#282C34"
INP = "#21252B"
BD = "#3E4451"
FG = "#E5E9F0"
MUTED = "#98A2B3"
BLUE = "#61AFEF"
GOLD = "#E5C07B"
RED = "#E06C75"
GREEN = "#98C379"


class App:
    def __init__(self, root):
        self.r = root
        self.r.title("Ed25519 Simulator")
        self.r.geometry("1100x660")
        self.r.configure(bg=BG)
        self.r.resizable(False, False)

        self.sk = random.randrange(1, L)
        self.pk = apply_double_and_add_method(G, self.sk, a, d, p)

        self.msg = ""
        self.R = None
        self.s = None
        self.note = ""
        self.mitm = tk.BooleanVar(value=True)
        self.px = 0
        self.paused = False
        self.busy = False

        self.img = None
        try:
            raw = Image.open("assets/laptop.jpg").resize((200, 165), Image.Resampling.LANCZOS)
            self.img = ImageTk.PhotoImage(raw)
        except Exception:
            pass

        self.ui()
        self.set_stat("Private key generated (hidden) | Public key ready.", MUTED)

    def ui(self):
        hdr = tk.Frame(self.r, bg=BG, pady=12)
        hdr.pack(fill="x")
        tk.Label(hdr, text="Ed25519 Digital Signature Simulator", font=("Segoe UI", 17, "bold"), fg=FG, bg=BG).pack()
        tk.Label(hdr, text="Sender → Network → Receiver", font=("Segoe UI", 10), fg=MUTED, bg=BG).pack()

        self.cv = tk.Canvas(self.r, width=1040, height=290, bg=CARD, highlightthickness=1, highlightbackground=BD)
        self.cv.pack(pady=6)
        self.cv.create_line(225, 145, 815, 145, fill=BD, width=4, dash=(8, 6))

        if self.img:
            self.cv.create_image(130, 138, image=self.img)
            self.cv.create_image(910, 138, image=self.img)
        else:
            self.cv.create_rectangle(45, 68, 215, 208, fill=INP, outline=BLUE, width=2)
            self.cv.create_rectangle(825, 68, 995, 208, fill=INP, outline=GREEN, width=2)

        self.cv.create_text(130, 245, text="SENDER", font=("Segoe UI", 11, "bold"), fill=BLUE)
        self.cv.create_text(910, 245, text="RECEIVER", font=("Segoe UI", 11, "bold"), fill=FG)

        self.rx_dot = self.cv.create_oval(885, 90, 935, 140, fill=INP, outline=BD, width=2)
        self.rx_txt = self.cv.create_text(910, 115, text="IDLE", font=("Segoe UI", 8, "bold"), fill=MUTED)

        self.cv.create_rectangle(450, 78, 590, 212, fill="#2C2428", outline=RED, width=2)
        self.cv.create_text(520, 102, text="HACKER", font=("Segoe UI", 10, "bold"), fill=RED)
        self.hk_txt = self.cv.create_text(520, 146, text="Monitoring...", font=("Segoe UI", 9), fill=MUTED)

        self.pkt = self.cv.create_oval(220, 131, 248, 159, fill=GOLD, outline=FG, width=2, state="hidden")
        self.pkt_lbl = self.cv.create_text(234, 116, text="MSG+SIG", font=("Segoe UI", 8, "bold"), fill=GOLD, state="hidden")

        row = tk.Frame(self.r, bg=BG)
        row.pack(fill="x", padx=30, pady=10)

        f1 = tk.LabelFrame(row, text=" 1. Sender ", font=("Segoe UI", 10, "bold"), fg=BLUE, bg=CARD, bd=1, relief="solid", padx=12, pady=10)
        f1.pack(side="left", fill="both", expand=True, padx=(0, 8))

        tk.Label(f1, text="Message:", fg=MUTED, bg=CARD, font=("Segoe UI", 9)).pack(anchor="w")
        self.ent = tk.Entry(f1, font=("Segoe UI", 11), bg=INP, fg=FG, insertbackground=FG, relief="flat", highlightthickness=1, highlightbackground=BD)
        self.ent.pack(fill="x", pady=6, ipady=4)
        self.ent.insert(0, "Hello, world!")

        tk.Checkbutton(f1, text="Pause at Hacker", variable=self.mitm, bg=CARD, fg=FG, selectcolor=INP, activebackground=CARD, activeforeground=FG).pack(anchor="w", pady=(0, 8))
        self.b_send = tk.Button(f1, text="Sign & Send →", font=("Segoe UI", 10, "bold"), bg=BLUE, fg="#1A1D23", relief="flat", pady=6, cursor="hand2", command=self.send)
        self.b_send.pack(fill="x")

        f2 = tk.LabelFrame(row, text=" 2. Hacker ", font=("Segoe UI", 10, "bold"), fg=RED, bg=CARD, bd=1, relief="solid", padx=12, pady=10)
        f2.pack(side="left", fill="both", expand=True, padx=8)

        opt = dict(bg="#352B2E", fg=FG, activebackground="#47373B", font=("Segoe UI", 9), relief="flat", pady=5, state="disabled", cursor="hand2")
        self.b_msg = tk.Button(f2, text="Modify Message (+ '!')", command=self.mod_msg, **opt)
        self.b_msg.pack(fill="x", pady=2)
        self.b_sig = tk.Button(f2, text="Modify Signature (s + 1)", command=self.mod_sig, **opt)
        self.b_sig.pack(fill="x", pady=2)
        self.b_frg = tk.Button(f2, text="Forge Message", command=self.forge, **opt)
        self.b_frg.pack(fill="x", pady=2)
        self.b_fwd = tk.Button(f2, text="Forward →", bg=RED, fg="#1A1D23", font=("Segoe UI", 9, "bold"), relief="flat", pady=6, state="disabled", cursor="hand2", command=self.fwd)
        self.b_fwd.pack(fill="x", pady=(8, 0))

        f3 = tk.LabelFrame(row, text=" 3. Receiver ", font=("Segoe UI", 10, "bold"), fg=GOLD, bg=CARD, bd=1, relief="solid", padx=12, pady=10)
        f3.pack(side="left", fill="both", expand=True, padx=(8, 0))

        self.rx_msg = tk.Label(f3, text="Message: (waiting...)", fg=MUTED, bg=CARD, font=("Segoe UI", 9), wraplength=240, justify="left")
        self.rx_msg.pack(anchor="w", pady=(0, 10))
        self.b_ver = tk.Button(f3, text="Verify", font=("Segoe UI", 10, "bold"), bg=GOLD, fg="#1A1D23", relief="flat", pady=6, state="disabled", cursor="hand2", command=self.verify)
        self.b_ver.pack(fill="x", pady=(0, 10))
        self.res = tk.Label(f3, text="", font=("Segoe UI", 10, "bold"), bg=CARD, wraplength=240)
        self.res.pack(anchor="center")

        bot = tk.Frame(self.r, bg=INP, pady=10, padx=24)
        bot.pack(side="bottom", fill="x")

        st = ttk.Style()
        st.theme_use("default")
        st.configure("S.Horizontal.TProgressbar", troughcolor=CARD, background=BLUE, thickness=8, borderwidth=0)
        self.bar = ttk.Progressbar(bot, style="S.Horizontal.TProgressbar", length=1000, mode="determinate")
        self.bar.pack(fill="x", pady=(0, 6))
        self.stat = tk.Label(bot, text="", font=("Consolas", 10), fg=MUTED, bg=INP, anchor="w")
        self.stat.pack(fill="x")

    def set_stat(self, txt, col=FG):
        self.stat.config(text=f"● {txt}", fg=col)

    def toggle_hk(self, on):
        st = "normal" if on else "disabled"
        for b in (self.b_msg, self.b_sig, self.b_frg, self.b_fwd):
            b.config(state=st)

    def send(self):
        if self.busy:
            return
        m = self.ent.get().strip()
        if not m:
            self.set_stat("Enter a message first.", RED)
            return

        self.note = ""
        self.res.config(text="")
        self.rx_msg.config(text="Message: (in transit...)", fg=MUTED)
        self.b_ver.config(state="disabled")
        self.b_send.config(state="disabled")
        self.toggle_hk(False)

        self.cv.itemconfig(self.rx_dot, fill=INP, outline=BD)
        self.cv.itemconfig(self.rx_txt, text="WAIT", fill=MUTED)
        self.cv.itemconfig(self.hk_txt, text="Monitoring...", fill=MUTED)

        self.set_stat("Signing message...", BLUE)
        self.msg = m
        self.R, self.s = sign_message(m, self.sk, self.pk)

        self.px = 220
        self.cv.coords(self.pkt, self.px, 131, self.px + 28, 159)
        self.cv.coords(self.pkt_lbl, self.px + 14, 116)
        self.cv.itemconfig(self.pkt, fill=BLUE, state="normal")
        self.cv.itemconfig(self.pkt_lbl, fill=BLUE, state="normal")

        self.busy = True
        self.bar["value"] = 0
        self.move()

    def move(self):
        if self.px < 800:
            if self.mitm.get() and not self.paused and self.px >= 506:
                self.paused = True
                self.busy = False
                self.cv.itemconfig(self.hk_txt, text="CAPTURED!", fill=RED)
                self.cv.itemconfig(self.pkt, fill=RED)
                self.cv.itemconfig(self.pkt_lbl, fill=RED)
                self.set_stat("Captured by Hacker!", RED)
                self.toggle_hk(True)
                return

            self.px += 6
            self.cv.coords(self.pkt, self.px, 131, self.px + 28, 159)
            self.cv.coords(self.pkt_lbl, self.px + 14, 116)
            pct = min(100, int((self.px - 220) / 5.8))
            self.bar["value"] = pct
            self.set_stat(f"Sending... {pct}%", BLUE)
            self.r.after(20, self.move)
        else:
            self.busy = False
            self.paused = False
            self.bar["value"] = 100
            self.cv.itemconfig(self.pkt, state="hidden")
            self.cv.itemconfig(self.pkt_lbl, state="hidden")
            self.cv.itemconfig(self.rx_dot, fill=GOLD, outline=FG)
            self.cv.itemconfig(self.rx_txt, text="NEW", fill="#1A1D23")
            self.rx_msg.config(text=f"Message: {self.msg}", fg=FG)
            self.b_ver.config(state="normal")
            self.b_send.config(state="normal")
            self.set_stat("Message received. Click Verify.", GOLD)

    def mod_msg(self):
        self.msg += "!"
        self.note = "Message modified!"
        self.cv.itemconfig(self.hk_txt, text="MSG MODIFIED", fill=GOLD)
        self.set_stat("Message modified. Forward to test.", RED)

    def mod_sig(self):
        self.s = (self.s + 1) % L
        self.note = "Signature modified!"
        self.cv.itemconfig(self.hk_txt, text="SIG MODIFIED", fill=GOLD)
        self.set_stat("Signature modified. Forward to test.", RED)

    def forge(self):
        fk = random.randrange(1, L)
        fp = apply_double_and_add_method(G, fk, a, d, p)
        self.msg = "Send $10,000 to Hacker"
        self.R, self.s = sign_message(self.msg, fk, fp)
        self.note = "Forged signature!"
        self.cv.itemconfig(self.hk_txt, text="FORGED MSG", fill=GOLD)
        self.set_stat("Message forged. Forward to test.", RED)

    def fwd(self):
        self.toggle_hk(False)
        self.cv.itemconfig(self.hk_txt, text="Forwarded", fill=MUTED)
        self.busy = True
        self.move()

    def verify(self):
        ok = verify_signature(self.msg, self.R, self.s, self.pk)
        if ok:
            self.cv.itemconfig(self.rx_dot, fill=GREEN, outline=FG)
            self.cv.itemconfig(self.rx_txt, text="OK", fill="#1A1D23")
            self.res.config(text="✔ VALID", fg=GREEN)
            self.set_stat("Signature is VALID.", GREEN)
        else:
            why = self.note or "Invalid signature!"
            self.cv.itemconfig(self.rx_dot, fill=RED, outline=FG)
            self.cv.itemconfig(self.rx_txt, text="FAIL", fill="#1A1D23")
            self.res.config(text=f"✖ INVALID: {why}", fg=RED)
            self.set_stat(f"Verification failed: {why}", RED)


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()