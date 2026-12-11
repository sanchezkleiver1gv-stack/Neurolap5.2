import numpy as np

from kivy.app import App
from kivy.clock import Clock
from kivy.graphics import Color, Ellipse, Line, RoundedRectangle
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.widget import Widget

from neurolab.core.brain import BrainModel


BG = (0.027, 0.067, 0.118, 1)
PANEL = (0.063, 0.141, 0.227, 1)
CYAN = (0.212, 0.863, 1, 1)
WHITE = (0.91, 0.96, 1, 1)


class BrainView(Widget):

    def __init__(self, brain, **kwargs):
        super().__init__(**kwargs)
        self.brain = brain
        self.bind(pos=self.draw, size=self.draw)
        Clock.schedule_interval(self.draw, 1 / 30)

    def draw(self, *args):
        self.canvas.clear()

        with self.canvas:
            Color(*PANEL)
            RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=[18]
            )

            points = self.brain.points
            activity = self.brain.neural_state

            if len(points) == 0:
                return

            scale = min(self.width, self.height) * 0.36

            for i, p in enumerate(points):
                x = self.center_x + p[0] * scale / 1.95
                y = self.center_y + p[1] * scale / 1.48

                intensity = float(activity[i])
                radius = 5 + intensity * 5

                if self.brain.hemisphere[i] == 0:
                    Color(0.20, 0.55 + intensity * 0.4, 1, 1)
                else:
                    Color(0.15, 0.85, 0.75 + intensity * 0.2, 1)

                Ellipse(
                    pos=(x-radius, y-radius),
                    size=(radius*2, radius*2)
                )


class NeuroLabApp(App):

    def build(self):
        self.brain = BrainModel()

        root = BoxLayout(
            orientation="vertical",
            padding=12,
            spacing=9
        )

        with root.canvas.before:
            Color(*BG)
            self.background = RoundedRectangle(
                pos=root.pos,
                size=root.size
            )

        root.bind(
            pos=lambda obj, val: setattr(
                self.background, "pos", val
            ),
            size=lambda obj, val: setattr(
                self.background, "size", val
            )
        )

        title = Label(
            text="[b]NEUROLAB[/b]  BETA 5.0",
            markup=True,
            font_size="23sp",
            color=CYAN,
            size_hint_y=None,
            height=48
        )
        root.add_widget(title)

        self.status = Label(
            text="LABORATORIO NEURONAL | SISTEMA ACTIVO",
            font_size="12sp",
            color=WHITE,
            size_hint_y=None,
            height=30
        )
        root.add_widget(self.status)

        self.view = BrainView(
            self.brain,
            size_hint_y=0.55
        )
        root.add_widget(self.view)

        self.info = Label(
            text="ONDAS CEREBRALES | ALFA 10 Hz",
            color=CYAN,
            size_hint_y=None,
            height=32
        )
        root.add_widget(self.info)

        waves = GridLayout(
            cols=5,
            spacing=5,
            size_hint_y=None,
            height=48
        )

        for name in self.brain.WAVES:
            button = Button(
                text=name,
                background_normal="",
                background_color=(0.05, 0.22, 0.34, 1),
                font_size="12sp"
            )
            button.bind(
                on_release=lambda instance, n=name:
                self.select_wave(n)
            )
            waves.add_widget(button)

        root.add_widget(waves)

        controls = GridLayout(
            cols=3,
            spacing=6,
            size_hint_y=None,
            height=48
        )

        actions = [
            ("INICIAR", self.start),
            ("PAUSAR", self.pause),
            ("APRENDER", self.learn),
            ("RECORDAR", self.recall),
            ("ESTIMULAR", self.stimulate),
            ("REGISTRAR", self.record)
        ]

        for name, callback in actions:
            button = Button(
                text=name,
                background_normal="",
                background_color=(0.06, 0.30, 0.43, 1),
                font_size="11sp"
            )
            button.bind(on_release=callback)
            controls.add_widget(button)

        root.add_widget(controls)

        self.result = Label(
            text="NEUROLAB LISTO",
            color=WHITE,
            font_size="12sp",
            size_hint_y=None,
            height=35
        )
        root.add_widget(self.result)

        Clock.schedule_interval(self.update, 0.04)

        return root

    def update(self, dt):
        self.brain.step()

        self.info.text = (
            f"ONDA {self.brain.selected_wave} | "
            f"FOTOGRAMA {self.brain.frame_number}"
        )

    def select_wave(self, name):
        self.brain.select_wave(name)
        self.result.text = "Onda seleccionada: " + name

    def start(self, instance):
        self.brain.running = True
        self.result.text = "SIMULACION ACTIVA"

    def pause(self, instance):
        self.brain.running = False
        self.result.text = "SIMULACION EN PAUSA"

    def learn(self, instance):
        name = self.brain.learn()
        self.result.text = "MEMORIA GUARDADA: " + name

    def recall(self, instance):
        name, percentage = self.brain.recall()
        self.result.text = f"{name} | SIMILITUD {percentage}%"

    def stimulate(self, instance):
        active = self.brain.toggle_stimulation()
        self.result.text = (
            "ESTIMULACION ACTIVA"
            if active else "ESTIMULACION DESACTIVADA"
        )

    def record(self, instance):
        record = self.brain.record_experiment()
        self.result.text = (
            f"REGISTRO {record['numero']} GUARDADO"
        )


if __name__ == "__main__":
    NeuroLabApp().run()
