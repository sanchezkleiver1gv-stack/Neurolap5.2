
import numpy as np


class BrainModel:

    def __init__(self):
        np.random.seed(21)

        self.N = 100
        self.learning_rate = 0.08

        self.WAVES = {
            "DELTA": (2, "#438dff", 1.0),
            "THETA": (6, "#b57aff", 0.8),
            "ALFA": (10, "#3cf5b2", 0.65),
            "BETA": (20, "#ffd166", 0.45),
            "GAMMA": (40, "#ff6685", 0.30)
        }

        self.selected_wave = "ALFA"
        self.running = True
        self.automatic = False
        self.stimulating = False
        self.frame_number = 0

        self.memories = []
        self.memory_names = []
        self.experiment_log = []

        self.weights = np.zeros(
            (self.N, self.N), dtype=float
        )

        self.neural_state = np.random.uniform(
            0.0, 0.2, self.N
        )

        self._create_brain()
        self._create_connections()

    def _create_brain(self):

        u = np.linspace(0, 2*np.pi, 100)
        v = np.linspace(0, np.pi, 70)

        self.U, self.V = np.meshgrid(u, v)

        folds = (
            1 + 0.045 *
            np.sin(9*self.U + 2*np.cos(5*self.V))
            * np.sin(8*self.V)
        )

        self.X = (
            2.1*np.cos(self.U)*np.sin(self.V)*folds
        )

        self.Y = (
            1.65*np.sin(self.U)*np.sin(self.V)*folds
        )

        self.Z = (
            1.45*np.cos(self.V)*folds
        )

        self.left_surface = self.X < -0.02
        self.right_surface = self.X > 0.02

        points = []

        while len(points) < self.N:
            p = np.random.uniform(-1, 1, 3)

            if np.sum(p**2) < 0.80:
                points.append([
                    p[0]*1.95,
                    p[1]*1.48,
                    p[2]*1.30
                ])

        self.points = np.array(points)

        self.hemisphere = np.where(
            self.points[:, 0] < 0, 0, 1
        )

    def _create_connections(self):

        self.connections = []

        for i in range(self.N):

            distances = np.linalg.norm(
                self.points - self.points[i],
                axis=1
            )

            nearest = np.argsort(distances)[1:4]

            for j in nearest:

                if i < j and (i, j) not in self.connections:
                    self.connections.append((i, j))

        for i, j in self.connections:
            self.weights[i, j] = 0.35
            self.weights[j, i] = 0.35

    def select_wave(self, name):

        if name in self.WAVES:
            self.selected_wave = name
            self.automatic = False

    def toggle_stimulation(self):

        self.stimulating = not self.stimulating
        return self.stimulating

    def learn(self):

        pattern = self.neural_state.copy()

        self.memories.append(pattern)

        self.memory_names.append(
            "Recuerdo " + str(len(self.memories))
        )

        for i, j in self.connections:

            reinforcement = pattern[i] * pattern[j]

            self.weights[i, j] += (
                self.learning_rate * reinforcement
            )

            self.weights[j, i] = self.weights[i, j]

        np.clip(
            self.weights, 0.0, 1.0,
            out=self.weights
        )

        return self.memory_names[-1]

    def recall(self):

        if not self.memories:
            return "MEMORIA VACIA", 0

        current = self.neural_state.copy()
        similarities = []

        for memory in self.memories:

            a = current - np.mean(current)
            b = memory - np.mean(memory)

            denominator = (
                np.linalg.norm(a) * np.linalg.norm(b)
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

        return self.memory_names[best], percentage

    def record_experiment(self):

        activity = np.clip(
            self.neural_state, 0, 1
        )

        left_activity = float(
            np.mean(activity[self.hemisphere == 0])
        )

        right_activity = float(
            np.mean(activity[self.hemisphere == 1])
        )

        mean_activity = float(np.mean(activity))

        hz, color, amplitude = self.WAVES[
            self.selected_wave
        ]

        record = {
            "numero": len(self.experiment_log) + 1,
            "onda": self.selected_wave,
            "frecuencia": hz,
            "actividad_media": mean_activity,
            "hemisferio_izquierdo": left_activity,
            "hemisferio_derecho": right_activity,
            "estimulacion": self.stimulating,
            "memorias": len(self.memories),
            "fotograma": self.frame_number
        }

        self.experiment_log.append(record)

        return record

    def step(self):

        if not self.running:
            return

        self.frame_number += 1
        f = self.frame_number

        if self.automatic and f % 125 == 0:

            names = list(self.WAVES.keys())
            current = names.index(self.selected_wave)

            self.selected_wave = names[
                (current + 1) % len(names)
            ]

        hz, color, amplitude = self.WAVES[
            self.selected_wave
        ]

        time = f * 0.04

        left_phase = (
            self.points[:, 0]*2 + time*hz*0.20
        )

        right_phase = (
            self.points[:, 1]*2 + time*hz*0.16 + 1.5
        )

        phases = np.where(
            self.hemisphere == 0,
            left_phase,
            right_phase
        )

        base_activity = (
            np.sin(phases) + 1
        ) / 2

        network_input = np.zeros(self.N)

        for i, j in self.connections:

            network_input[i] += (
                self.neural_state[j] * self.weights[i, j]
            )

            network_input[j] += (
                self.neural_state[i] * self.weights[j, i]
            )

        network_input /= 3

        external = np.zeros(self.N)

        if self.stimulating:
            external[:15] = 0.85

        target = np.clip(
            0.48*base_activity
            + 0.28*network_input
            + external,
            0, 1
        )

        self.neural_state = (
            0.82*self.neural_state
            + 0.18*target
        )

        self.neural_state = np.clip(
            self.neural_state, 0, 1
        )

        return {
            "activity": self.neural_state.copy(),
            "wave": self.selected_wave,
            "frequency": hz,
            "color": color,
            "amplitude": amplitude,
            "frame": self.frame_number
        }
