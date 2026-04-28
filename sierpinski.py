"""
₊ ‧ . ° . ⋆ Triángulo de Sierpinski — Juego del Caos ⋆ . ° . ₊

Instrucciones:
- Abrir terminal
- Ejecutar el comando:
  python sierpinski.py
- Hacer click en iniciar

Dependencias: Python 3 estándar (tkinter incluido)
"""

import tkinter as tk
import random

WIDTH, HEIGHT = 680, 600
CANVAS_H = 500
PAD = 52
DELAY_MS = 5
POINTS_PER_TICK = 50

PINK_BG      = "#1a0a14"
PINK_LIGHT   = "#fbeaf0"
PINK_MID     = "#f4c0d1"
PINK_MAIN    = "#D4537E"
PINK_DARK    = "#72243e"
PINK_ACCENT  = "#ff99c2"

DIE_TO_VERTEX = {1: 0, 2: 0, 3: 1, 4: 1, 5: 2, 6: 2}
VERTEX_LABELS = ["A", "B", "C"]
VERTEX_COLORS = ["#ff99c2", "#ffb3d9", "#ff6fa3"]

cx = WIDTH / 2
VERTICES = [
    (cx,          PAD),
    (PAD,         CANVAS_H - PAD),
    (WIDTH - PAD, CANVAS_H - PAD),
]


class SierpinskiCuteApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("₊ ‧ . ° . ⋆ Triángulo de Sierpinski — Juego del Caos ⋆ . ° . ₊")
        self.root.configure(bg=PINK_LIGHT)
        self.root.resizable(False, False)

        self.iterations = 0
        self.running = False
        self.px = cx
        self.py = CANVAS_H / 2
        self._after_id = None

        self._build_ui()
        self._draw_frame()

    def _build_ui(self):
        title = tk.Label(
            self.root,
            text="☆ Triángulo de Sierpinski ☆",
            bg=PINK_LIGHT, fg=PINK_DARK,
            font=("Arial", 14, "bold")
        )
        title.pack(pady=(10, 4))

        self.canvas = tk.Canvas(
            self.root, width=WIDTH, height=CANVAS_H,
            bg=PINK_BG, highlightthickness=2,
            highlightbackground=PINK_MID
        )
        self.canvas.pack(padx=0, pady=0)

        # ── Tarjetas de estadísticas ──────────────────────────────
        stats_frame = tk.Frame(self.root, bg=PINK_LIGHT, pady=6)
        stats_frame.pack(fill="x", padx=10)

        lbl_s = dict(bg="white", fg=PINK_MAIN, font=("Arial", 9, "bold"))

        for col, (label, attr, w) in enumerate([
            ("iteraciones", "lbl_iter",   8),
            ("dado",        "lbl_die",    8),
            ("vértice",     "lbl_vertex", 8),
            ("estado",      "lbl_state",  12),   # más ancho para "paso a paso"
        ]):
            f = tk.Frame(stats_frame, bg=PINK_MID, padx=10, pady=6)
            f.grid(row=0, column=col, padx=4, pady=4, sticky="ew")
            stats_frame.columnconfigure(col, weight=1)
            tk.Label(f, text=label, **lbl_s).pack()
            lbl = tk.Label(
                f,
                text="—" if label != "estado" else "lista",
                width=w,
                bg="white", fg=PINK_DARK,          # fondo blanco restaurado
                font=("Arial", 12, "bold")
            )
            lbl.pack()
            setattr(self, attr, lbl)

        # ── Fila de controles: botones izq | sliders der ──────────
        ctrl = tk.Frame(self.root, bg=PINK_LIGHT, pady=6)
        ctrl.pack(fill="x", padx=14)

        BTN_STYLE = dict(
            font=("Arial", 10, "bold"), relief="flat",
            cursor="hand2", padx=12, pady=5, bd=0
        )

        # — Lado izquierdo: botones —
        btn_side = tk.Frame(ctrl, bg=PINK_LIGHT)
        btn_side.pack(side="left")

        self.btn_start = tk.Button(
            btn_side, text="▶  Iniciar",
            bg=PINK_MAIN, fg="white",
            activebackground=PINK_DARK, activeforeground="white",
            command=self.toggle_run, **BTN_STYLE
        )
        self.btn_start.pack(side="left", padx=(0, 6))

        for text, cmd in [("✦ Paso", self.single_step), ("✕ Reiniciar", self.reset)]:
            tk.Button(
                btn_side, text=text,
                bg=PINK_MID, fg=PINK_DARK,
                activebackground=PINK_MAIN, activeforeground="white",
                command=cmd, **BTN_STYLE
            ).pack(side="left", padx=4)

        # — Lado derecho: sliders en grid (alineación exacta) —
        sliders = tk.Frame(ctrl, bg=PINK_LIGHT)
        sliders.pack(side="right")

        # Velocidad
        tk.Label(sliders, text="velocidad:", bg=PINK_LIGHT, fg=PINK_MAIN,
                 font=("Arial", 9), anchor="e", width=11
                 ).grid(row=0, column=0, sticky="e", padx=(0, 4), pady=1)
        self.speed_var = tk.IntVar(value=POINTS_PER_TICK)
        tk.Scale(
            sliders, from_=1, to=500, orient="horizontal",
            variable=self.speed_var, length=190,
            bg=PINK_LIGHT, fg=PINK_DARK, troughcolor=PINK_MID,
            highlightthickness=0, sliderrelief="flat",
            activebackground=PINK_MAIN, showvalue=True
        ).grid(row=0, column=1, sticky="w", pady=1)
        tk.Label(sliders, text="pts/tick", bg=PINK_LIGHT, fg=PINK_MAIN,
                 font=("Arial", 9)).grid(row=0, column=2, sticky="w", padx=(4, 0))

        # Proporción
        tk.Label(sliders, text="proporción:", bg=PINK_LIGHT, fg=PINK_MAIN,
                 font=("Arial", 9), anchor="e", width=11
                 ).grid(row=1, column=0, sticky="e", padx=(0, 4), pady=1)
        self.prop_var = tk.DoubleVar(value=0.5)
        tk.Scale(
            sliders, from_=0.1, to=0.9, resolution=0.05,
            orient="horizontal", variable=self.prop_var,
            length=190, bg=PINK_LIGHT, fg=PINK_DARK, troughcolor=PINK_MID,
            highlightthickness=0, sliderrelief="flat",
            activebackground=PINK_MAIN, showvalue=True,
            command=self._update_prop_label
        ).grid(row=1, column=1, sticky="w", pady=1)
        self.lbl_prop_val = tk.Label(
            sliders, text="0.50", width=4,
            bg=PINK_MID, fg=PINK_DARK, font=("Arial", 9, "bold")
        )
        self.lbl_prop_val.grid(row=1, column=2, sticky="w", padx=(4, 0))

    def _update_prop_label(self, val):
        self.lbl_prop_val.config(text=f"{float(val):.2f}")

    def _draw_frame(self):
        self.canvas.delete("frame")
        pts = [c for v in VERTICES for c in v]
        self.canvas.create_polygon(
            pts, outline="#f4c0d1", fill="", width=1, tags="frame"
        )
        for i, (vx, vy) in enumerate(VERTICES):
            r = 7
            self.canvas.create_oval(
                vx-r, vy-r, vx+r, vy+r,
                fill=VERTEX_COLORS[i], outline="", tags="frame"
            )
            off = -16 if i == 0 else 18
            anchor = "s" if i == 0 else "n"
            self.canvas.create_text(
                vx, vy + off,
                text=VERTEX_LABELS[i],
                fill=VERTEX_COLORS[i],
                font=("Arial", 11, "bold"),
                anchor=anchor, tags="frame"
            )
            h_off = -28 if i == 0 else 32
            self.canvas.create_text(
                vx, vy + h_off,
                text="★",
                fill="#f4c0d1",
                font=("Arial", 10),
                anchor=anchor, tags="frame"
            )

    def _point_color(self):
        t = min(1.0, self.iterations / 12000)
        r = int(220 + 35 * t)
        g = int(80 + 80 * t)
        b = int(130 + 80 * t)
        return f"#{r:02x}{g:02x}{b:02x}"

    def _do_steps(self, n: int):
        prop = self.prop_var.get()
        for _ in range(n):
            die = random.randint(1, 6)
            vi = DIE_TO_VERTEX[die]
            vx, vy = VERTICES[vi]
            self.px = self.px + (vx - self.px) * prop
            self.py = self.py + (vy - self.py) * prop
            self.iterations += 1
            color = self._point_color()
            self.canvas.create_rectangle(
                self.px, self.py, self.px + 1.5, self.py + 1.5,
                fill=color, outline=""
            )
        self.lbl_iter.config(text=f"{self.iterations:,}")
        self.lbl_die.config(text=str(die))
        self.lbl_vertex.config(text=VERTEX_LABELS[vi], fg=VERTEX_COLORS[vi])

    def _tick(self):
        if not self.running:
            return
        self._do_steps(self.speed_var.get())
        self._after_id = self.root.after(DELAY_MS, self._tick)

    def toggle_run(self):
        self.running = not self.running
        if self.running:
            self.btn_start.config(text="⏸  Pausar")
            self.lbl_state.config(text="corriendo", fg=PINK_MAIN)
            self._tick()
        else:
            self.btn_start.config(text="▶  Continuar")
            self.lbl_state.config(text="pausado", fg=PINK_DARK)
            if self._after_id:
                self.root.after_cancel(self._after_id)

    def single_step(self):
        if self.running:
            return
        self._do_steps(1)
        self.lbl_state.config(text="paso a paso", fg=PINK_DARK)

    def reset(self):
        if self.running:
            self.toggle_run()
        self.iterations = 0
        self.px = cx
        self.py = CANVAS_H / 2
        self.canvas.delete("all")
        self._draw_frame()
        self.lbl_iter.config(text="0")
        self.lbl_die.config(text="—")
        self.lbl_vertex.config(text="—", fg=PINK_DARK)
        self.lbl_state.config(text="lista", fg=PINK_DARK)
        self.btn_start.config(text="▶  Iniciar")


if __name__ == "__main__":
    root = tk.Tk()
    app = SierpinskiCuteApp(root)
    root.mainloop()