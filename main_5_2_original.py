
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Button

# ==================================================
# NEUROLAB 5.2
# CEREBRO ARTIFICIAL Y LABORATORIO EXPERIMENTAL
# HISTORIAL VISUAL
# ==================================================

np.random.seed(21)

BG = "#07111e"
PANEL = "#10243a"
WHITE = "#e9f5ff"
CYAN = "#36dcff"

WAVES = {
    "DELTA": (2, "#438dff", 1.0),
    "THETA": (6, "#b57aff", 0.8),
    "ALFA": (10, "#3cf5b2", 0.65),
    "BETA": (20, "#ffd166", 0.45),
    "GAMMA": (40, "#ff6685", 0.30)
}

selected = ["ALFA"]
running = [True]
automatic = [False]
stimulating = [False]
frame_number = [0]

# ==================================================
# RED NEURONAL, APRENDIZAJE Y MEMORIA
# ==================================================

N = 100
learning_rate = 0.08

memories = []
memory_names = []

recognition_text = "SIN RECUERDOS"
last_message = "Sistema iniciado"

weights = np.zeros((N, N), dtype=float)
neural_state = np.random.uniform(0.0, 0.2, N)

# ==================================================
# REGISTRO DE EXPERIMENTOS
# ==================================================

experiment_log = []

# ==================================================
# VENTANA PRINCIPAL
# ==================================================

plt.close("all")

fig = plt.figure(figsize=(13, 10))
fig.patch.set_facecolor(BG)

fig.suptitle(
    "NEUROLAB 5.2",
    color=CYAN,
    fontsize=23,
    fontweight="bold",
    y=0.975
)

fig.text(
    0.5, 0.94,
    "CEREBRO ARTIFICIAL - LABORATORIO EXPERIMENTAL",
    color=WHITE,
    ha="center",
    fontsize=10
)

# ==================================================
# DISTRIBUCION ORIGINAL
# ==================================================

ax_brain = fig.add_axes(
    [0.025, 0.36, 0.48, 0.53],
    projection="3d"
)

ax_wave = fig.add_axes(
    [0.55, 0.65, 0.40, 0.21]
)

ax_activity = fig.add_axes(
    [0.55, 0.39, 0.40, 0.17]
)

for ax in [ax_brain, ax_wave, ax_activity]:
    ax.set_facecolor(PANEL)

# ==================================================
# CEREBRO 3D
# GEOMETRIA ORIGINAL CONSERVADA
# ==================================================

u = np.linspace(0, 2*np.pi, 100)
v = np.linspace(0, np.pi, 70)

U, V = np.meshgrid(u, v)

folds = (
    1 + 0.045 *
    np.sin(9*U + 2*np.cos(5*V))
    * np.sin(8*V)
)

X = 2.1*np.cos(U)*np.sin(V)*folds
Y = 1.65*np.sin(U)*np.sin(V)*folds
Z = 1.45*np.cos(V)*folds

left = X < -0.02
right = X > 0.02

ax_brain.plot_surface(
    np.where(left, X, np.nan),
    np.where(left, Y, np.nan),
    np.where(left, Z, np.nan),
    color="#1769b0",
    alpha=0.40,
    linewidth=0
)

ax_brain.plot_surface(
    np.where(right, X, np.nan),
    np.where(right, Y, np.nan),
    np.where(right, Z, np.nan),
    color="#1688ae",
    alpha=0.40,
    linewidth=0
)

# ==================================================
# GENERAR NEURONAS
# DISTRIBUCION ORIGINAL
# ==================================================

points = []

while len(points) < N:

    p = np.random.uniform(-1, 1, 3)

    if np.sum(p**2) < 0.80:

        points.append([
            p[0]*1.95,
            p[1]*1.48,
            p[2]*1.30
        ])

points = np.array(points)

hemisphere = np.where(
    points[:, 0] < 0,
    0,
    1
)

# ==================================================
# CONEXIONES NEURONALES
# ==================================================

connections = []

for i in range(N):

    distances = np.linalg.norm(
        points - points[i],
        axis=1
    )

    nearest = np.argsort(distances)[1:4]

    for j in nearest:

        if i < j and (i, j) not in connections:
            connections.append((i, j))

for i, j in connections:
    weights[i, j] = 0.35
    weights[j, i] = 0.35

lines = []

for i, j in connections:

    line, = ax_brain.plot(
        [points[i, 0], points[j, 0]],
        [points[i, 1], points[j, 1]],
        [points[i, 2], points[j, 2]],
        color=CYAN,
        alpha=0.12,
        linewidth=0.7
    )

    lines.append(line)

neurons = ax_brain.scatter(
    points[:, 0],
    points[:, 1],
    points[:, 2],
    color=CYAN,
    s=18,
    depthshade=False
)

pulse_scatter = ax_brain.scatter(
    [], [], [],
    color="white",
    s=45,
    depthshade=False
)

# ==================================================
# CONFIGURACION ORIGINAL DEL CEREBRO
# NO MODIFICAR GEOMETRIA
# ==================================================

ax_brain.set_xlim(-2.4, 2.4)
ax_brain.set_ylim(-1.9, 1.9)
ax_brain.set_zlim(-1.7, 1.7)

ax_brain.set_box_aspect((1.4, 1.1, 1))

ax_brain.view_init(
    elev=20,
    azim=35
)

ax_brain.set_axis_off()

# ==================================================
# GRAFICA EEG SIMULADA
# ==================================================

t = np.linspace(-1, 0, 500)

signal_line, = ax_wave.plot(
    t,
    np.zeros_like(t),
    color="#3cf5b2",
    linewidth=1.7
)

ax_wave.set_title(
    "SENAL CEREBRAL SIMULADA",
    color=WHITE
)

ax_wave.set_ylim(-1.5, 1.5)
ax_wave.set_xlim(-1, 0)

ax_wave.set_ylabel("Amplitud", color=WHITE)
ax_wave.set_xlabel("Tiempo", color=WHITE)

ax_wave.tick_params(colors=WHITE)
ax_wave.grid(alpha=0.15)

# ==================================================
# ACTIVIDAD POR HEMISFERIO
# ==================================================

left_bar = ax_activity.barh(
    [1],
    [0],
    color="#438dff",
    height=0.35
)

right_bar = ax_activity.barh(
    [0],
    [0],
    color="#ff6685",
    height=0.35
)

ax_activity.set_yticks([0, 1])

ax_activity.set_yticklabels(
    ["Derecho", "Izquierdo"],
    color=WHITE
)

ax_activity.set_xlim(0, 1)

ax_activity.set_title(
    "ACTIVIDAD POR HEMISFERIO",
    color=WHITE
)

ax_activity.tick_params(axis="x", colors=WHITE)

# ==================================================
# INFORMACION DEL SISTEMA
# ==================================================

info = fig.text(
    0.04, 0.295,
    "",
    color=WHITE,
    fontsize=8.5,
    family="monospace"
)

status = fig.text(
    0.73, 0.295,
    "SISTEMA ACTIVO",
    color="#3cf5b2",
    fontsize=9
)

message = fig.text(
    0.55, 0.345,
    "MEMORIA: 0 | SIN RECUERDOS",
    color="#ffd166",
    fontsize=8.5
)

# ==================================================
# SELECTORES DE ONDAS
# ==================================================

wave_buttons = []
wave_names = list(WAVES.keys())

wave_x = [
    0.07,
    0.25,
    0.43,
    0.61,
    0.79
]

def select_wave(name):

    selected[0] = name
    automatic[0] = False

    message.set_text("ONDA SELECCIONADA: " + name)
    message.set_color(WAVES[name][1])


for x, name in zip(wave_x, wave_names):

    button_ax = fig.add_axes([
        x, 0.205, 0.13, 0.05
    ])

    button = Button(
        button_ax,
        name,
        color=PANEL,
        hovercolor="#20486a"
    )

    button.label.set_color(WAVES[name][1])
    button.label.set_fontweight("bold")

    button.on_clicked(
        lambda event, n=name: select_wave(n)
    )

    wave_buttons.append(button)

# ==================================================
# APRENDIZAJE ARTIFICIAL
# ==================================================

def learn_pattern(event):

    pattern = neural_state.copy()

    memories.append(pattern)

    memory_names.append(
        "Recuerdo " + str(len(memories))
    )

    for i, j in connections:

        reinforcement = pattern[i] * pattern[j]

        weights[i, j] += (
            learning_rate * reinforcement
        )

        weights[j, i] = weights[i, j]

    np.clip(weights, 0.0, 1.0, out=weights)

    message.set_text(
        "APRENDIDO: recuerdo " + str(len(memories))
    )

    message.set_color("#3cf5b2")


# ==================================================
# RECONOCIMIENTO DE MEMORIA
# ==================================================

def recall_memory(event):

    global recognition_text

    if not memories:

        recognition_text = "MEMORIA VACIA"

        message.set_text("PRIMERO PULSA APRENDER")
        message.set_color("#ff6685")

        return

    current = neural_state.copy()
    similarities = []

    for memory in memories:

        a = current - np.mean(current)
        b = memory - np.mean(memory)

        denominator = (
            np.linalg.norm(a) *
            np.linalg.norm(b)
        )

        if denominator == 0:
            similarity = 0.0
        else:
            similarity = float(
                np.dot(a, b) / denominator
            )

        similarities.append(similarity)

    best = int(np.argmax(similarities))

    percentage = int(
        max(0, similarities[best]) * 100
    )

    recognition_text = (
        memory_names[best]
        + " ("
        + str(percentage)
        + "%)"
    )

    message.set_text("RECONOCIDO: " + recognition_text)
    message.set_color("#3cf5b2")


# ==================================================
# ESTIMULACION
# ==================================================

def stimulate(event):

    stimulating[0] = not stimulating[0]

    if stimulating[0]:

        message.set_text("ESTIMULACION ACTIVADA")
        message.set_color("#ffd166")

    else:

        message.set_text("ESTIMULACION DESACTIVADA")
        message.set_color(WHITE)


# ==================================================
# REGISTRAR EXPERIMENTO
# ==================================================

def record_experiment(event):

    activity = np.clip(neural_state, 0, 1)

    left_activity = float(
        np.mean(activity[hemisphere == 0])
    )

    right_activity = float(
        np.mean(activity[hemisphere == 1])
    )

    mean_activity = float(np.mean(activity))

    hz, color, amplitude = WAVES[selected[0]]

    record = {
        "numero": len(experiment_log) + 1,
        "onda": selected[0],
        "frecuencia": hz,
        "actividad_media": mean_activity,
        "hemisferio_izquierdo": left_activity,
        "hemisferio_derecho": right_activity,
        "estimulacion": stimulating[0],
        "memorias": len(memories),
        "fotograma": frame_number[0]
    }

    experiment_log.append(record)

    message.set_text(
        "EXPERIMENTO "
        + str(record["numero"])
        + " REGISTRADO"
    )

    message.set_color("#3cf5b2")

    print("\nEXPERIMENTO REGISTRADO:", record["numero"])


# ==================================================
# HISTORIAL VISUAL - NEUROLAB 5.2
# ==================================================

history_page = [0]
history_page_size = 4

history_ax = fig.add_axes(
    [0.08, 0.27, 0.84, 0.60]
)

history_ax.set_facecolor("#10243a")
history_ax.set_xlim(0, 1)
history_ax.set_ylim(0, 1)
history_ax.set_xticks([])
history_ax.set_yticks([])
history_ax.set_visible(False)

for spine in history_ax.spines.values():
    spine.set_color(CYAN)
    spine.set_linewidth(2)

history_ax.text(
    0.04, 0.94,
    "NEUROLAB - HISTORIAL EXPERIMENTAL",
    color=CYAN,
    fontsize=13,
    fontweight="bold",
    transform=history_ax.transAxes
)

history_text = history_ax.text(
    0.04, 0.84,
    "",
    color=WHITE,
    fontsize=9,
    family="monospace",
    verticalalignment="top",
    transform=history_ax.transAxes
)

history_page_text = history_ax.text(
    0.50, 0.08,
    "",
    color="#ffd166",
    fontsize=9,
    ha="center",
    transform=history_ax.transAxes
)

# BOTONES DEL HISTORIAL

prev_ax = fig.add_axes([0.22, 0.29, 0.15, 0.045])
next_ax = fig.add_axes([0.43, 0.29, 0.15, 0.045])
close_ax = fig.add_axes([0.64, 0.29, 0.15, 0.045])

prev_button = Button(
    prev_ax,
    "ANTERIOR",
    color="#17435b",
    hovercolor="#2679a8"
)

next_button = Button(
    next_ax,
    "SIGUIENTE",
    color="#17435b",
    hovercolor="#2679a8"
)

close_button = Button(
    close_ax,
    "CERRAR",
    color="#7b263c",
    hovercolor="#b83b55"
)

for b in [prev_button, next_button, close_button]:
    b.label.set_color(WHITE)
    b.label.set_fontsize(8)

prev_ax.set_visible(False)
next_ax.set_visible(False)
close_ax.set_visible(False)


def refresh_history():

    total = len(experiment_log)

    if total == 0:

        history_text.set_text(
            "NO HAY EXPERIMENTOS REGISTRADOS.\n\n"
            "Regresa al laboratorio y pulsa REGISTRAR."
        )

        history_page_text.set_text("0 EXPERIMENTOS")
        return

    total_pages = (
        total + history_page_size - 1
    ) // history_page_size

    history_page[0] = max(
        0,
        min(history_page[0], total_pages - 1)
    )

    start = history_page[0] * history_page_size
    end = min(start + history_page_size, total)

    output = ""

    for record in experiment_log[start:end]:

        output += (
            "\n------------------------------------\n"
            f" EXPERIMENTO #{record['numero']}\n"
            "------------------------------------\n"
            f" Onda: {record['onda']}\n"
            f" Frecuencia: {record['frecuencia']} Hz\n"
            f" Actividad media: {record['actividad_media']:.3f}\n"
            f" Hemisferio izquierdo: "
            f"{record['hemisferio_izquierdo']:.3f}\n"
            f" Hemisferio derecho: "
            f"{record['hemisferio_derecho']:.3f}\n"
            f" Estimulacion: "
            f"{'ACTIVA' if record['estimulacion'] else 'INACTIVA'}\n"
            f" Recuerdos almacenados: {record['memorias']}\n"
            f" Fotograma: {record['fotograma']}\n"
        )

    history_text.set_text(output)

    history_page_text.set_text(
        f"EXPERIMENTOS {start + 1}-{end} "
        f"| PAGINA {history_page[0] + 1}/{total_pages}"
    )


def show_experiments(event):

    history_page[0] = 0

    refresh_history()

    history_ax.set_visible(True)
    prev_ax.set_visible(True)
    next_ax.set_visible(True)
    close_ax.set_visible(True)

    fig.canvas.draw_idle()


def previous_history(event):

    history_page[0] -= 1

    refresh_history()
    fig.canvas.draw_idle()


def next_history(event):

    history_page[0] += 1

    refresh_history()
    fig.canvas.draw_idle()


def close_history(event):

    history_ax.set_visible(False)
    prev_ax.set_visible(False)
    next_ax.set_visible(False)
    close_ax.set_visible(False)

    fig.canvas.draw_idle()


prev_button.on_clicked(previous_history)
next_button.on_clicked(next_history)
close_button.on_clicked(close_history)

# ==================================================
# CONTROLES DE SIMULACION
# ==================================================

def start_simulation(event):

    running[0] = True

    status.set_text("SISTEMA ACTIVO")
    status.set_color("#3cf5b2")


def pause_simulation(event):

    running[0] = False

    status.set_text("SISTEMA PAUSADO")
    status.set_color("#ff6685")


def automatic_mode(event):

    automatic[0] = not automatic[0]
    running[0] = True

    if automatic[0]:
        message.set_text("MODO AUTOMATICO ACTIVADO")
    else:
        message.set_text("MODO AUTOMATICO DESACTIVADO")


def reset_simulation(event):

    frame_number[0] = 0

    pulse_data.clear()

    neural_state[:] = np.random.uniform(
        0.0, 0.2, N
    )

    selected[0] = "ALFA"

    automatic[0] = False
    stimulating[0] = False

    message.set_text(
        "ACTIVIDAD REINICIADA - MEMORIA CONSERVADA"
    )

    message.set_color(WHITE)
    status.set_text("SISTEMA REINICIADO")


# ==================================================
# BOTONES INFERIORES
# ==================================================

control_specs = [
    ("INICIAR", 0.025, start_simulation),
    ("PAUSAR", 0.16, pause_simulation),
    ("AUTO", 0.295, automatic_mode),
    ("REINICIAR", 0.43, reset_simulation),
    ("APRENDER", 0.565, learn_pattern),
    ("RECORDAR", 0.70, recall_memory),
    ("ESTIMULAR", 0.835, stimulate)
]

control_buttons = []

for label, x, callback in control_specs:

    button_ax = fig.add_axes([
        x, 0.095, 0.12, 0.06
    ])

    button = Button(
        button_ax,
        label,
        color=PANEL,
        hovercolor="#20486a"
    )

    button.label.set_color(WHITE)
    button.label.set_fontsize(8)

    button.on_clicked(callback)

    control_buttons.append(button)

# ==================================================
# BOTONES EXPERIMENTALES
# ==================================================

experiment_specs = [
    ("REGISTRAR", 0.31, record_experiment),
    ("HISTORIAL", 0.57, show_experiments)
]

experiment_buttons = []

for label, x, callback in experiment_specs:

    button_ax = fig.add_axes([
        x, 0.025, 0.15, 0.045
    ])

    button = Button(
        button_ax,
        label,
        color="#17435b",
        hovercolor="#2679a8"
    )

    button.label.set_color(CYAN)
    button.label.set_fontsize(8)

    button.on_clicked(callback)

    experiment_buttons.append(button)

# ==================================================
# GENERADOR DE IMPULSOS
# ==================================================

pulse_data = []

def create_pulse():

    i, j = connections[
        np.random.randint(len(connections))
    ]

    pulse_data.append({
        "start": points[i].copy(),
        "end": points[j].copy(),
        "progress": 0.0,
        "speed": np.random.uniform(0.035, 0.075)
    })


# ==================================================
# MOTOR DE ANIMACION
# ==================================================

def update(frame):

    if not running[0]:
        return []

    frame_number[0] += 1

    f = frame_number[0]

    if automatic[0] and f % 125 == 0:

        index = wave_names.index(selected[0])

        selected[0] = wave_names[
            (index + 1) % len(wave_names)
        ]

    name = selected[0]

    hz, color, amplitude = WAVES[name]

    time = f * 0.04

    # ACTIVIDAD BASE

    left_phase = (
        points[:, 0] * 2.0
        + time * hz * 0.20
    )

    right_phase = (
        points[:, 1] * 2.0
        + time * hz * 0.16
        + 1.5
    )

    phases = np.where(
        hemisphere == 0,
        left_phase,
        right_phase
    )

    base_activity = (
        np.sin(phases) + 1
    ) / 2

    # ACTIVIDAD DE LA RED

    network_input = np.zeros(N)

    for i, j in connections:

        strength = weights[i, j]

        network_input[i] += (
            neural_state[j] * strength
        )

        network_input[j] += (
            neural_state[i] * strength
        )

    network_input /= 3.0

    # ESTIMULACION

    external = np.zeros(N)

    if stimulating[0]:
        external[:15] = 0.85

    target = np.clip(
        0.48 * base_activity
        + 0.28 * network_input
        + external,
        0.0,
        1.0
    )

    neural_state[:] = (
        0.82 * neural_state
        + 0.18 * target
    )

    activity = np.clip(neural_state, 0, 1)

    # EEG SIMULADO

    signal = amplitude * np.sin(
        2 * np.pi * hz * (t + time)
    )

    signal += 0.10 * np.sin(
        2 * np.pi * (hz * 0.5) * (t + time)
    )

    signal += 0.035 * np.random.randn(len(t))

    signal_line.set_ydata(signal)
    signal_line.set_color(color)

    # LUMINOSIDAD NEURONAL

    rgb = np.zeros((N, 3))

    rgb[:, 0] = 0.08 + activity * 0.25
    rgb[:, 1] = 0.35 + activity * 0.65
    rgb[:, 2] = 0.65 + activity * 0.35

    neurons.set_color(rgb)
    neurons.set_sizes(10 + activity * 38)

    # CONEXIONES

    for line, (i, j) in zip(lines, connections):

        strength = (
            activity[i] + activity[j]
        ) / 2

        learned_strength = weights[i, j]

        line.set_color(color)

        line.set_alpha(
            0.06
            + strength * 0.35
            + learned_strength * 0.35
        )

        line.set_linewidth(
            0.4
            + strength * 0.8
            + learned_strength * 0.8
        )

    # IMPULSOS

    if f % 3 == 0 and len(pulse_data) < 45:
        create_pulse()

    pulse_positions = []
    active_pulses = []

    for pulse in pulse_data:

        pulse["progress"] += pulse["speed"]

        if pulse["progress"] >= 1:
            continue

        position = (
            pulse["start"]
            + (
                pulse["end"] - pulse["start"]
            ) * pulse["progress"]
        )

        pulse_positions.append(position)
        active_pulses.append(pulse)

    pulse_data[:] = active_pulses

    if pulse_positions:

        pp = np.array(pulse_positions)

        pulse_scatter._offsets3d = (
            pp[:, 0],
            pp[:, 1],
            pp[:, 2]
        )

        pulse_scatter.set_color(color)

    else:

        pulse_scatter._offsets3d = (
            [],
            [],
            []
        )

    # ACTIVIDAD POR HEMISFERIO

    left_activity = np.mean(
        activity[hemisphere == 0]
    )

    right_activity = np.mean(
        activity[hemisphere == 1]
    )

    left_bar[0].set_width(left_activity)
    right_bar[0].set_width(right_activity)

    # INFORMACION DEL SISTEMA

    info.set_text(
        f"ONDA: {name}     FRECUENCIA: {hz} Hz\n"
        f"NEURONAS: {N}     CONEXIONES: {len(connections)}\n"
        f"RECUERDOS: {len(memories)}     "
        f"APRENDIZAJE: ACTIVO\n"
        f"IMPULSOS ACTIVOS: {len(pulse_data)}"
    )

    status.set_text(
        "MODO AUTOMATICO"
        if automatic[0]
        else "SISTEMA ACTIVO"
    )

    status.set_color(color)

    return (
        [signal_line, neurons, pulse_scatter]
        + lines
    )


# ==================================================
# INICIAR SISTEMA
# ==================================================

ani = FuncAnimation(
    fig,
    update,
    interval=40,
    blit=False,
    cache_frame_data=False
)

plt.show()
