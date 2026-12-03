import tkinter as tk
import math
import random

# ==========================================================
# PHOTOELECTRIC EFFECT - ANIMATED VISUAL SIMULATION
# ==========================================================

root = tk.Tk()
root.title("Photoelectric Effect - Python Simulation")
root.geometry("1280x820")
root.minsize(950, 650)
root.configure(bg="#050b14")

# Physical constants
h = 6.62607015e-34
e = 1.602176634e-19
c = 299792458

frequency = tk.DoubleVar(value=7.0)       # x 10^14 Hz
intensity = tk.DoubleVar(value=50.0)      # %
work_function = tk.DoubleVar(value=2.0)   # eV

paused = False
frame = 0

photons = []
electrons = []
bursts = []


# ---------------- PHYSICS ----------------

def photon_energy():
    return h * frequency.get() * 1e14 / e


def threshold_frequency():
    return (work_function.get() * e / h) / 1e14


def max_kinetic_energy():
    return max(0.0, photon_energy() - work_function.get())


def stopping_voltage():
    return max_kinetic_energy()


def threshold_wavelength():
    f0 = threshold_frequency() * 1e14
    return c / f0 * 1e9 if f0 > 0 else 0


def emission():
    return photon_energy() >= work_function.get()


# ---------------- HEADER ----------------

header = tk.Frame(root, bg="#091b2d", height=75)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(
    header,
    text="PHOTOELECTRIC EFFECT",
    font=("Arial", 25, "bold"),
    bg="#091b2d",
    fg="#21e6ff"
).pack(pady=(8, 0))

tk.Label(
    header,
    text="PYTHON-BASED PHYSICS SIMULATION",
    font=("Arial", 9, "bold"),
    bg="#091b2d",
    fg="#a7c2d4"
).pack()


# ---------------- MAIN ----------------

main = tk.Frame(root, bg="#050b14")
main.pack(fill="both", expand=True, padx=10, pady=10)


# ---------------- CONTROL PANEL ----------------

controls = tk.Frame(main, bg="#0c1b2c", width=295)
controls.pack(side="left", fill="y", padx=(0, 10))
controls.pack_propagate(False)

tk.Label(
    controls,
    text="EXPERIMENT CONTROLS",
    bg="#0c1b2c",
    fg="white",
    font=("Arial", 14, "bold")
).pack(pady=(15, 10))


# ---------------- UPDATE ----------------

def update():
    freq_text.config(text=f"{frequency.get():.1f} x 10^14 Hz")
    intensity_text.config(text=f"{intensity.get():.0f} %")
    work_text.config(text=f"{work_function.get():.1f} eV")

    photon_label.config(
        text=f"Photon Energy: {photon_energy():.2f} eV"
    )
    threshold_label.config(
        text=f"Threshold Frequency: {threshold_frequency():.2f} x 10^14 Hz"
    )
    ke_label.config(
        text=f"Maximum K.E.: {max_kinetic_energy():.2f} eV"
    )
    stop_label.config(
        text=f"Stopping Voltage: {stopping_voltage():.2f} V"
    )
    wave_label.config(
        text=f"Threshold Wavelength: {threshold_wavelength():.1f} nm"
    )

    if emission():
        status_label.config(
            text="● PHOTOELECTRONS EMITTED",
            fg="#49f28c"
        )
    else:
        status_label.config(
            text="● NO EMISSION",
            fg="#ff5d73"
        )


def slider(title, variable, lo, hi, resolution, color):
    tk.Label(
        controls,
        text=title,
        bg="#0c1b2c",
        fg="white",
        font=("Arial", 9, "bold")
    ).pack()

    value = tk.Label(
        controls,
        text="",
        bg="#0c1b2c",
        fg=color,
        font=("Arial", 10, "bold")
    )
    value.pack()

    tk.Scale(
        controls,
        variable=variable,
        from_=lo,
        to=hi,
        resolution=resolution,
        orient="horizontal",
        length=250,
        showvalue=False,
        bg="#0c1b2c",
        fg="white",
        troughcolor="#263d55",
        highlightthickness=0,
        activebackground=color,
        command=lambda _: update()
    ).pack(pady=(0, 7))

    return value


freq_text = slider(
    "Incident Frequency",
    frequency, 3, 12, 0.1, "#21e6ff"
)

intensity_text = slider(
    "Light Intensity",
    intensity, 0, 100, 1, "#ffd447"
)

work_text = slider(
    "Metal Work Function",
    work_function, 1, 5, 0.1, "#ff5d73"
)


# ---------------- LIVE RESULTS ----------------

box = tk.Frame(
    controls,
    bg="#102840",
    highlightbackground="#28516d",
    highlightthickness=1
)
box.pack(fill="x", padx=8, pady=5)

tk.Label(
    box,
    text="LIVE RESULTS",
    bg="#102840",
    fg="white",
    font=("Arial", 10, "bold")
).pack(pady=6)

photon_label = tk.Label(
    box, bg="#102840", fg="#ffd447",
    font=("Arial", 8, "bold")
)
threshold_label = tk.Label(
    box, bg="#102840", fg="#bf9cff",
    font=("Arial", 8, "bold")
)
ke_label = tk.Label(
    box, bg="#102840", fg="#21e6ff",
    font=("Arial", 8, "bold")
)
stop_label = tk.Label(
    box, bg="#102840", fg="#49f28c",
    font=("Arial", 8, "bold")
)
wave_label = tk.Label(
    box, bg="#102840", fg="#ff9f68",
    font=("Arial", 8, "bold")
)
status_label = tk.Label(
    box, bg="#102840",
    font=("Arial", 9, "bold")
)

for widget in (
    photon_label,
    threshold_label,
    ke_label,
    stop_label,
    wave_label,
    status_label
):
    widget.pack(pady=1)


# ---------------- BUTTONS ----------------

button_row = tk.Frame(controls, bg="#0c1b2c")
button_row.pack(pady=8)


def toggle_pause():
    global paused
    paused = not paused
    pause_button.config(
        text="▶ RESUME" if paused else "⏸ PAUSE"
    )


def reset():
    global frame, paused
    photons.clear()
    electrons.clear()
    bursts.clear()
    frame = 0
    paused = False

    frequency.set(7.0)
    intensity.set(50.0)
    work_function.set(2.0)

    pause_button.config(text="⏸ PAUSE")
    update()


pause_button = tk.Button(
    button_row,
    text="⏸ PAUSE",
    command=toggle_pause,
    width=11,
    bg="#087f9c",
    fg="white",
    relief="flat",
    font=("Arial", 9, "bold")
)
pause_button.grid(row=0, column=0, padx=3)

tk.Button(
    button_row,
    text="↻ RESET",
    command=reset,
    width=11,
    bg="#304d70",
    fg="white",
    relief="flat",
    font=("Arial", 9, "bold")
).grid(row=0, column=1, padx=3)


def show_formulas():

    win = tk.Toplevel(root)
    win.title("Photoelectric Effect - Formulas")
    win.geometry("760x540")
    win.minsize(700, 500)
    win.configure(bg="#081421")

    # ---------------- HEADER ----------------

    tk.Label(
        win,
        text="PHOTOELECTRIC EFFECT FORMULAS",
        font=("Arial", 20, "bold"),
        bg="#081421",
        fg="#21e6ff"
    ).pack(pady=(18, 4))

    tk.Label(
        win,
        text="Key equations used in the simulation",
        font=("Arial", 9),
        bg="#081421",
        fg="#9db8ca"
    ).pack(pady=(0, 12))

    # ---------------- FORMULA GRID ----------------

    formula_area = tk.Frame(
        win,
        bg="#081421"
    )
    formula_area.pack(
        fill="both",
        expand=True,
        padx=18,
        pady=4
    )

    formulas = [
        ("1. Einstein's Photoelectric Equation",
         "Kmax = hf − φ"),

        ("2. Photon Energy",
         "E = hf"),

        ("3. Work Function",
         "φ = hf₀"),

        ("4. Threshold Frequency",
         "f₀ = φ / h"),

        ("5. Stopping Potential",
         "eV₀ = Kmax"),

        ("6. Threshold Wavelength",
         "λ₀ = c / f₀"),

        ("7. Photon Energy in eV",
         "E(eV) = hf / e"),

        ("8. Maximum Kinetic Energy",
         "Kmax = ½mv²"),

        ("9. Energy Conservation",
         "hf = φ + Kmax"),

        ("10. Emission Condition",
         "hf ≥ φ"),

        ("11. No Emission Condition",
         "hf < φ"),

        ("12. Threshold Condition",
         "E = φ at f = f₀")
    ]

    # Two-column layout so everything fits on screen.
    for i, (title, equation) in enumerate(formulas):

        row = i // 2
        col = i % 2

        card = tk.Frame(
            formula_area,
            bg="#102840",
            highlightbackground="#28516d",
            highlightthickness=1
        )

        card.grid(
            row=row,
            column=col,
            padx=7,
            pady=6,
            sticky="nsew"
        )

        tk.Label(
            card,
            text=title,
            font=("Arial", 9, "bold"),
            bg="#102840",
            fg="#ffd447",
            wraplength=300
        ).pack(
            pady=(8, 2)
        )

        tk.Label(
            card,
            text=equation,
            font=("Arial", 14, "bold"),
            bg="#102840",
            fg="white"
        ).pack(
            pady=(0, 9)
        )

    for r in range(6):
        formula_area.rowconfigure(r, weight=1)

    formula_area.columnconfigure(0, weight=1)
    formula_area.columnconfigure(1, weight=1)

    # ---------------- CLOSE BUTTON ----------------

    tk.Button(
        win,
        text="CLOSE",
        command=win.destroy,
        bg="#304d70",
        fg="white",
        activebackground="#087f9c",
        activeforeground="white",
        relief="flat",
        font=("Arial", 9, "bold"),
        padx=30,
        pady=6
    ).pack(pady=(5, 12))

tk.Button(
    controls,
    text="📐 SHOW PHOTOELECTRIC FORMULAS",
    command=show_formulas,
    bg="#6c3fa3",
    fg="white",
    relief="flat",
    font=("Arial", 8, "bold"),
    padx=5,
    pady=6
).pack(fill="x", padx=10, pady=4)

tk.Label(
    controls,
    text="WATCH THE PARTICLES\n"
         "🟡 Photon → Emitter\n"
         "🔵 Electron → Collector",
    bg="#0c1b2c",
    fg="#9db8ca",
    font=("Arial", 8, "bold"),
    justify="center"
).pack(pady=7)


# ---------------- CANVAS ----------------

lab = tk.Frame(main, bg="#050b14")
lab.pack(side="right", fill="both", expand=True)

canvas = tk.Canvas(
    lab,
    bg="#020812",
    highlightbackground="#1e425b",
    highlightthickness=1
)
canvas.pack(fill="both", expand=True)


# ---------------- PARTICLE CREATION ----------------

def create_photon():
    W = canvas.winfo_width()
    H = canvas.winfo_height()

    if W < 500 or H < 400:
        return

    photons.append({
        "x": 85,
        "y": random.randint(160, max(170, H - 160)),
        "speed": 4.0 + frequency.get() * 0.25
    })


def create_electron(y):
    electrons.append({
        "x": 340,
        "y": y,
        "speed": 2.5 + max_kinetic_energy() * 1.5
    })


# ---------------- DRAW ----------------

def draw():
    canvas.delete("all")

    W = canvas.winfo_width()
    H = canvas.winfo_height()

    if W < 500 or H < 400:
        return

    # Background particles
    for i in range(35):
        x = (i * 173 + frame * (i % 2)) % W
        y = (i * 71) % H

        canvas.create_oval(
            x, y, x + 2, y + 2,
            fill="#34576e",
            outline=""
        )

    canvas.create_text(
        W / 2, 25,
        text="ANIMATED PHOTOELECTRIC EXPERIMENT",
        fill="#21e6ff",
        font=("Arial", 14, "bold")
    )

    left = 40
    right = W - 40
    top = 60
    bottom = H - 115

    emitter = 300
    collector = W - 240

    # Chamber
    canvas.create_rectangle(
        left, top, right, bottom,
        outline="#28506b",
        width=2
    )

    # Emitter
    canvas.create_rectangle(
        emitter, 120,
        emitter + 34, bottom - 20,
        fill="#c7d0d8",
        outline="white",
        width=2
    )

    # Collector
    canvas.create_rectangle(
        collector, 120,
        collector + 34, bottom - 20,
        fill="#c7d0d8",
        outline="white",
        width=2
    )

    canvas.create_text(
        emitter + 17, 100,
        text="EMITTER",
        fill="white",
        font=("Arial", 10, "bold")
    )

    canvas.create_text(
        collector + 17, 100,
        text="COLLECTOR",
        fill="white",
        font=("Arial", 10, "bold")
    )

    # Paths
    for y in range(150, bottom - 35, 35):
        canvas.create_line(
            85, y, emitter - 8, y,
            fill="#665d2b",
            dash=(3, 7)
        )

        canvas.create_line(
            emitter + 40, y,
            collector - 8, y,
            fill="#12465b",
            dash=(3, 8)
        )

    # Polarity
    canvas.create_text(
        emitter + 17, bottom + 12,
        text="−",
        fill="#ff5d73",
        font=("Arial", 18, "bold")
    )

    canvas.create_text(
        collector + 17, bottom + 12,
        text="+",
        fill="#49f28c",
        font=("Arial", 18, "bold")
    )

    # Status
    if emission():
        canvas.create_rectangle(
            W / 2 - 165, 42,
            W / 2 + 165, 68,
            fill="#063522",
            outline="#49f28c"
        )
        canvas.create_text(
            W / 2, 55,
            text="● PHOTOELECTRONS EMITTED",
            fill="#49f28c",
            font=("Arial", 9, "bold")
        )
    else:
        canvas.create_rectangle(
            W / 2 - 165, 42,
            W / 2 + 165, 68,
            fill="#3b111c",
            outline="#ff5d73"
        )
        canvas.create_text(
            W / 2, 55,
            text="● NO EMISSION: hf < φ",
            fill="#ff5d73",
            font=("Arial", 9, "bold")
        )

    # Photons
    for p in photons:
        x = p["x"]
        y = p["y"]

        for r in (15, 11, 7):
            canvas.create_oval(
                x-r, y-r, x+r, y+r,
                outline="#ffd447"
            )

        canvas.create_oval(
            x-6, y-6, x+6, y+6,
            fill="#fff3a3",
            outline="#ffd447",
            width=2
        )

        canvas.create_line(
            x-35, y, x-8, y,
            fill="#ffb52e",
            width=3
        )

    # Electrons
    for q in electrons:
        x = q["x"]
        y = q["y"]

        canvas.create_line(
            x-50, y, x-10, y,
            fill="#07526b",
            width=8
        )

        canvas.create_line(
            x-42, y, x-10, y,
            fill="#1a9ac0",
            width=3
        )

        canvas.create_oval(
            x-17, y-17, x+17, y+17,
            outline="#07526b",
            width=3
        )

        canvas.create_oval(
            x-12, y-12, x+12, y+12,
            fill="#21e6ff",
            outline="#b8f7ff",
            width=2
        )

        canvas.create_text(
            x, y,
            text="−",
            fill="#02141d",
            font=("Arial", 10, "bold")
        )

    # Sparks
    for x, y, life in bursts:
        r = max(1, life / 2)

        canvas.create_oval(
            x-r, y-r, x+r, y+r,
            fill="#fff0a0",
            outline=""
        )

        if life > 5:
            canvas.create_line(
                x-r*2, y, x+r*2, y,
                fill="#ffd447"
            )
            canvas.create_line(
                x, y-r*2, x, y+r*2,
                fill="#ffd447"
            )

    canvas.create_text(
        125, bottom - 35,
        text="INCIDENT LIGHT",
        fill="#ffd447",
        font=("Arial", 9, "bold")
    )

    canvas.create_text(
        W / 2, bottom + 35,
        text=f"f = {frequency.get():.1f} x 10^14 Hz    "
             f"I = {intensity.get():.0f}%    "
             f"φ = {work_function.get():.1f} eV",
        fill="#a7c2d4",
        font=("Arial", 10, "bold")
    )


# ---------------- ANIMATION ----------------

def animate():
    global frame

    if not paused:
        frame += 1

        # More intensity = more photons
        probability = 0.025 + intensity.get() / 1000

        if random.random() < probability:
            create_photon()

        # Move photons
        for p in photons[:]:
            p["x"] += p["speed"]

            if p["x"] >= 300:
                y = p["y"]
                photons.remove(p)

                if emission():
                    create_electron(y)
                    bursts.append([300, y, 18])

        # Move electrons
        W = canvas.winfo_width()

        for q in electrons[:]:
            q["x"] += q["speed"]

            if q["x"] >= W - 245:
                electrons.remove(q)

        # Fade sparks
        for s in bursts[:]:
            s[2] -= 1

            if s[2] <= 0:
                bursts.remove(s)

    draw()
    root.after(30, animate)


# ---------------- START ----------------

update()
animate()
root.mainloop()
