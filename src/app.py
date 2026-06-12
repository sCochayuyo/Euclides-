"""
RSA Explorer — Euclides & Euclides Extendido
Requiere: pip install customtkinter
Coloca este archivo junto a simple.py y extended.py
"""

import time
import customtkinter as ctk
from simple import euclides
from extended import euclides_extendido


# ─── Configuración de tema ────────────────────────────────────────────────────
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Paleta personalizada
BG        = "#0D1117"
PANEL     = "#161B22"
BORDER    = "#30363D"
BLUE      = "#58A6FF"
GREEN     = "#3FB950"
RED       = "#F85149"
YELLOW    = "#D29922"
TEXT      = "#E6EDF3"
TEXT_MUTED= "#8B949E"
MONO_FONT = ("JetBrains Mono", 12)
MONO_SM   = ("JetBrains Mono", 11)
LABEL_FONT= ("Segoe UI", 12)
TITLE_FONT= ("Segoe UI", 20, "bold")
SUB_FONT  = ("Segoe UI", 11)


# ─── Tracing de pasos ────────────────────────────────────────────────────────

def euclides_con_pasos(a: int, b: int):
    """Ejecuta Euclides y registra cada paso de división."""
    pasos = []

    def _recursivo(a, b):
        if b == 0:
            return a
        cociente = a // b
        resto    = a % b
        pasos.append((a, cociente, b, resto))
        return _recursivo(b, resto)

    mcd = _recursivo(a, b)
    return mcd, pasos


def euclides_extendido_con_pasos(a: int, b: int):
    """Ejecuta Euclides Extendido y registra la back-substitution."""
    pasos = []

    def _recursivo(a, b):
        if b == 0:
            pasos.append((a, 1, 0, "caso base"))
            return a, 1, 0
        mcd, x1, y1 = _recursivo(b, a % b)
        x = y1
        y = x1 - (a // b) * y1
        pasos.append((a, b, x1, y1, x, y, a // b))
        return mcd, x, y

    mcd, x, y = _recursivo(a, b)
    return mcd, x, y, pasos


# ─── Widgets personalizados ───────────────────────────────────────────────────

class SectionLabel(ctk.CTkLabel):
    def __init__(self, master, text, color=BLUE, **kw):
        super().__init__(
            master, text=text,
            font=("Segoe UI", 11, "bold"),
            text_color=color,
            **kw
        )


class CodeBox(ctk.CTkTextbox):
    """Cuadro de texto estilo terminal para mostrar pasos."""
    def __init__(self, master, **kw):
        super().__init__(
            master,
            font=MONO_SM,
            fg_color=BG,
            text_color=TEXT,
            border_color=BORDER,
            border_width=1,
            corner_radius=6,
            wrap="none",
            state="disabled",
            **kw
        )
        # Tags de color
        self._textbox.tag_config("step",    foreground=TEXT_MUTED)
        self._textbox.tag_config("result",  foreground=BLUE)
        self._textbox.tag_config("ok",      foreground=GREEN)
        self._textbox.tag_config("warn",    foreground=RED)
        self._textbox.tag_config("accent",  foreground=YELLOW)
        self._textbox.tag_config("header",  foreground=TEXT, font=("Segoe UI", 11, "bold"))

    def clear(self):
        self.configure(state="normal")
        self.delete("1.0", "end")
        self.configure(state="disabled")

    def append(self, text, tag=""):
        self.configure(state="normal")
        if tag:
            self._textbox.insert("end", text, tag)
        else:
            self.insert("end", text)
        self.configure(state="disabled")
        self.see("end")


# ─── Ventana principal ────────────────────────────────────────────────────────

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("RSA Explorer — Algoritmos de Euclides")
        self.geometry("1100x720")
        self.minsize(900, 600)
        self.configure(fg_color=BG)
        self._anim_ids = []   # IDs de animaciones activas

        self._build_ui()

    # ── Construcción de la UI ─────────────────────────────────────────────────

    def _build_ui(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self._build_header()
        self._build_body()

    def _build_header(self):
        header = ctk.CTkFrame(self, fg_color=PANEL, corner_radius=0,
                              border_color=BORDER, border_width=1)
        header.grid(row=0, column=0, sticky="ew")
        header.grid_columnconfigure(3, weight=1)

        # Título
        title_frame = ctk.CTkFrame(header, fg_color="transparent")
        title_frame.grid(row=0, column=0, padx=(20, 40), pady=14)

        ctk.CTkLabel(
            title_frame, text="🔐 RSA Explorer",
            font=TITLE_FONT, text_color=TEXT
        ).pack(side="left")
        ctk.CTkLabel(
            title_frame, text="  Euclides & Euclides Extendido",
            font=("Segoe UI", 12), text_color=TEXT_MUTED
        ).pack(side="left", pady=(4, 0))

        # Input e
        ctk.CTkLabel(header, text="e  (clave pública)",
                     font=SUB_FONT, text_color=TEXT_MUTED).grid(
            row=0, column=1, padx=(0, 4), sticky="e")
        self.entry_e = ctk.CTkEntry(
            header, width=160, placeholder_text="ej. 48",
            font=MONO_FONT, fg_color=BG, border_color=BORDER,
            text_color=TEXT, corner_radius=6
        )
        self.entry_e.grid(row=0, column=2, padx=(0, 20))

        # Input φ(n)
        ctk.CTkLabel(header, text="φ(n)",
                     font=SUB_FONT, text_color=TEXT_MUTED).grid(
            row=0, column=3, padx=(0, 4), sticky="e")
        self.entry_phi = ctk.CTkEntry(
            header, width=220, placeholder_text="ej. 18",
            font=MONO_FONT, fg_color=BG, border_color=BORDER,
            text_color=TEXT, corner_radius=6
        )
        self.entry_phi.grid(row=0, column=4, padx=(0, 20))

        # Botón calcular
        self.btn = ctk.CTkButton(
            header, text="▶  Calcular", width=140,
            font=("Segoe UI", 13, "bold"),
            fg_color=BLUE, hover_color="#1F6FEB",
            text_color="#0D1117", corner_radius=6,
            command=self._on_calcular
        )
        self.btn.grid(row=0, column=5, padx=(0, 20))

        # Bind Enter
        self.entry_e.bind("<Return>", lambda e: self._on_calcular())
        self.entry_phi.bind("<Return>", lambda e: self._on_calcular())

        # Barra de tiempos
        self.timing_frame = ctk.CTkFrame(header, fg_color="transparent")
        self.timing_frame.grid(row=1, column=0, columnspan=6,
                               padx=20, pady=(0, 10), sticky="w")

        self.lbl_time_e = ctk.CTkLabel(
            self.timing_frame, text="⏱  Euclides: —",
            font=SUB_FONT, text_color=TEXT_MUTED)
        self.lbl_time_e.pack(side="left", padx=(0, 30))

        self.lbl_time_ext = ctk.CTkLabel(
            self.timing_frame, text="⏱  Extendido: —",
            font=SUB_FONT, text_color=TEXT_MUTED)
        self.lbl_time_ext.pack(side="left")

    def _build_body(self):
        body = ctk.CTkFrame(self, fg_color="transparent")
        body.grid(row=1, column=0, sticky="nsew", padx=16, pady=16)
        body.grid_columnconfigure(0, weight=1)
        body.grid_columnconfigure(1, weight=1)
        body.grid_rowconfigure(0, weight=1)

        # Panel izquierdo — Euclides
        self.panel_e = self._make_panel(body, "EUCLIDES", BLUE, 0)

        # Separador vertical
        sep = ctk.CTkFrame(body, width=1, fg_color=BORDER)
        sep.grid(row=0, column=0, columnspan=2, sticky="ns",
                 padx=(body.winfo_reqwidth() // 2, 0))  # centrado aproximado

        # Panel derecho — Extendido
        self.panel_ext = self._make_panel(body, "EUCLIDES EXTENDIDO", YELLOW, 1)

    def _make_panel(self, parent, title, accent, col):
        frame = ctk.CTkFrame(parent, fg_color=PANEL,
                             corner_radius=10,
                             border_color=BORDER, border_width=1)
        frame.grid(row=0, column=col, sticky="nsew",
                   padx=(0 if col else 0, 8 if col == 0 else 0))
        frame.grid_columnconfigure(0, weight=1)
        frame.grid_rowconfigure(2, weight=1)

        # Título del panel
        ctk.CTkLabel(frame, text=title,
                     font=("Segoe UI", 13, "bold"),
                     text_color=accent).grid(
            row=0, column=0, padx=16, pady=(14, 4), sticky="w")

        # Resumen (MCD, coeficientes, etc.)
        summary = ctk.CTkFrame(frame, fg_color=BG,
                               corner_radius=6,
                               border_color=BORDER, border_width=1)
        summary.grid(row=1, column=0, sticky="ew", padx=12, pady=(0, 8))
        summary.grid_columnconfigure(0, weight=1)

        # CodeBox de pasos
        box = CodeBox(frame, height=380)
        box.grid(row=2, column=0, sticky="nsew", padx=12, pady=(0, 12))

        return {"frame": frame, "summary": summary, "box": box}

    # ── Lógica de cálculo ─────────────────────────────────────────────────────

    def _on_calcular(self):
        # Limpiar animaciones previas
        for aid in self._anim_ids:
            self.after_cancel(aid)
        self._anim_ids.clear()

        # Validar inputs
        try:
            e   = int(self.entry_e.get().strip())
            phi = int(self.entry_phi.get().strip())
        except ValueError:
            self._flash_error("⚠  Ingresa números enteros válidos en ambos campos.")
            return

        if e <= 0 or phi <= 0:
            self._flash_error("⚠  Los valores deben ser enteros positivos.")
            return

        # Limpiar paneles
        self.panel_e["box"].clear()
        self.panel_ext["box"].clear()
        for w in self.panel_e["summary"].winfo_children():
            w.destroy()
        for w in self.panel_ext["summary"].winfo_children():
            w.destroy()

        self.btn.configure(state="disabled", text="Calculando…")

        # ── Euclides ──
        t0 = time.perf_counter()
        mcd, pasos_e = euclides_con_pasos(e, phi)
        t1 = time.perf_counter()
        dt_e = (t1 - t0) * 1000

        # ── Euclides Extendido ──
        t2 = time.perf_counter()
        mcd2, x, y, pasos_ext = euclides_extendido_con_pasos(e, phi)
        t3 = time.perf_counter()
        dt_ext = (t3 - t2) * 1000

        # Tiempos
        self.lbl_time_e.configure(
            text=f"⏱  Euclides: {dt_e:.4f} ms", text_color=BLUE)
        self.lbl_time_ext.configure(
            text=f"⏱  Extendido: {dt_ext:.4f} ms", text_color=YELLOW)

        # Renderizar resúmenes
        self._render_summary_e(mcd, e, phi)
        self._render_summary_ext(mcd, x, y, e, phi)

        # Animar pasos con typewriter
        lines_e   = self._format_pasos_euclides(pasos_e, mcd)
        lines_ext = self._format_pasos_extendido(pasos_ext, x, y, e, phi)

        self._typewriter(self.panel_e["box"],   lines_e,   delay=60)
        self._typewriter(self.panel_ext["box"], lines_ext, delay=60)

        self.btn.configure(state="normal", text="▶  Calcular")

    # ── Resumen Euclides ──────────────────────────────────────────────────────

    def _render_summary_e(self, mcd, e, phi):
        s = self.panel_e["summary"]
        s.grid_columnconfigure(0, weight=1)

        coprimos = mcd == 1
        color_mcd = GREEN if coprimos else RED
        status_txt = "✓  Son coprimos — e válido para RSA" if coprimos \
                     else "✗  No son coprimos — e inválido para RSA"

        ctk.CTkLabel(s,
                     text=f"MCD({e}, {phi}) = {mcd}",
                     font=("JetBrains Mono", 14, "bold"),
                     text_color=color_mcd).grid(
            row=0, column=0, padx=12, pady=(10, 2), sticky="w")

        ctk.CTkLabel(s, text=status_txt,
                     font=SUB_FONT,
                     text_color=color_mcd).grid(
            row=1, column=0, padx=12, pady=(0, 10), sticky="w")

    # ── Resumen Extendido ─────────────────────────────────────────────────────

    def _render_summary_ext(self, mcd, x, y, e, phi):
        s = self.panel_ext["summary"]
        s.grid_columnconfigure(0, weight=1)
        s.grid_columnconfigure(1, weight=1)

        if mcd != 1:
            ctk.CTkLabel(s, text="No aplica — MCD ≠ 1",
                         font=SUB_FONT, text_color=RED).grid(
                row=0, column=0, padx=12, pady=10, sticky="w")
            return

        d = x % phi
        verif = e * x + phi * y
        verif_ok = verif == 1

        # Coeficientes
        ctk.CTkLabel(s,
                     text=f"x = {x}   y = {y}",
                     font=("JetBrains Mono", 13, "bold"),
                     text_color=YELLOW).grid(
            row=0, column=0, padx=12, pady=(10, 2), sticky="w")

        # d inverso modular
        ctk.CTkLabel(s,
                     text=f"d = x mod φ(n) = {d}",
                     font=MONO_FONT, text_color=BLUE).grid(
            row=1, column=0, padx=12, pady=(0, 2), sticky="w")

        # Verificación
        v_color = GREEN if verif_ok else RED
        v_text  = f"e·x + φ(n)·y = {verif}  {'✓' if verif_ok else '✗'}"
        ctk.CTkLabel(s, text=v_text,
                     font=SUB_FONT, text_color=v_color).grid(
            row=2, column=0, padx=12, pady=(0, 2), sticky="w")

        inv_ok  = (e * d) % phi == 1
        i_color = GREEN if inv_ok else RED
        i_text  = f"(e × d) mod φ(n) = {(e*d) % phi}  {'✓' if inv_ok else '✗'}"
        ctk.CTkLabel(s, text=i_text,
                     font=SUB_FONT, text_color=i_color).grid(
            row=3, column=0, padx=12, pady=(0, 10), sticky="w")

    # ── Formatear líneas ──────────────────────────────────────────────────────

    def _format_pasos_euclides(self, pasos, mcd):
        """Devuelve lista de (texto, tag) para el CodeBox."""
        lines = []
        lines.append(("  Pasos de división:\n\n", "header"))
        for i, (a, q, b, r) in enumerate(pasos, 1):
            lines.append((f"  {i:>2}. {a} = {q}·{b} + {r}\n", "step"))
        lines.append(("\n", ""))
        lines.append((f"  MCD = {mcd}\n", "result"))
        return lines

    def _format_pasos_extendido(self, pasos, x, y, e, phi):
        lines = []
        lines.append(("  Back-substitution:\n\n", "header"))
        # Filtrar solo pasos con 7 elementos (no el caso base)
        pasos_reales = [p for p in pasos if len(p) == 7]
        for i, (a, b, x1, y1, xi, yi, q) in enumerate(pasos_reales, 1):
            lines.append((
                f"  {i:>2}. a={a}, b={b} → x={xi}, y={yi}  (q={q})\n",
                "step"
            ))
        lines.append(("\n", ""))
        lines.append((f"  Solución: x = {x},  y = {y}\n", "result"))

        if e is not None and phi is not None:
            d = x % phi
            lines.append(("\n", ""))
            lines.append(("  Aplicación RSA:\n", "header"))
            lines.append((f"  d = {x} mod {phi}\n", "step"))
            lines.append((f"  d = {d}\n", "accent"))
            inv = (e * d) % phi
            tag = "ok" if inv == 1 else "warn"
            lines.append((f"\n  Comprobación: ({e} × {d}) mod {phi} = {inv}  "
                           + ("✓\n" if inv == 1 else "✗\n"), tag))
        return lines

    # ── Animación typewriter ──────────────────────────────────────────────────

    def _typewriter(self, box, lines, delay=55):
        """Escribe líneas una a una con retardo."""
        def _step(idx):
            if idx >= len(lines):
                return
            text, tag = lines[idx]
            box.append(text, tag)
            aid = self.after(delay * idx, lambda i=idx+1: _step(i))
            self._anim_ids.append(aid)

        _step(0)

    # ── Mensaje de error ──────────────────────────────────────────────────────

    def _flash_error(self, msg):
        win = ctk.CTkToplevel(self)
        win.title("Error")
        win.geometry("420x110")
        win.resizable(False, False)
        win.configure(fg_color=PANEL)
        win.grab_set()
        ctk.CTkLabel(win, text=msg, font=LABEL_FONT,
                     text_color=RED, wraplength=380).pack(pady=20)
        ctk.CTkButton(win, text="OK", width=80,
                      fg_color=BLUE, text_color=BG,
                      command=win.destroy).pack()


# ─── Entrada ──────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app = App()
    app.mainloop()