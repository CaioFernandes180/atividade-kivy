import os
os.environ['KIVY_GL_BACKEND'] = 'angle_sdl2'

from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.clock import Clock

from modbus_client import ModbusClientWrapper


class AppModbus(MDApp):

    def build(self):
        self.modbus = ModbusClientWrapper()
        self.evento = None
        self.tipo = "holding"

        return Builder.load_file("modbus.kv")

    # ---------------- CONEXÃO ----------------
    def conectar(self):
        ip = self.root.ids.ip.text
        porta = int(self.root.ids.porta.text)

        ok = self.modbus.connect(ip, porta)

        self.root.ids.resultado.text = "Conectado" if ok else "Falha"

    # ---------------- TIPO ----------------
    def set_tipo(self, tipo):
        self.tipo = tipo
        self.root.ids.resultado.text = f"Tipo: {tipo}"
        print("TIPO ATUAL:", tipo)

    # ---------------- LEITURA ----------------
    def ler(self):
        try:
            addr = int(self.root.ids.endereco.text)
            valor = self._ler_modbus(addr)

            self.root.ids.resultado.text = str(valor)

            if self.root.ids.recorrente.active:
                if self.evento is None:
                    self.evento = Clock.schedule_interval(self.loop, 1)
            else:
                self.parar_loop()

        except Exception as e:
            self.root.ids.resultado.text = f"Erro leitura: {e}"

    def loop(self, dt):
        try:
            addr = int(self.root.ids.endereco.text)
            valor = self._ler_modbus(addr)
            self.root.ids.resultado.text = str(valor)
        except:
            self.parar_loop()

    def parar_loop(self):
        if self.evento:
            self.evento.cancel()
            self.evento = None

    # ---------------- ESCRITA ----------------
    def escrever(self):
        try:
            addr = int(self.root.ids.endereco.text)
            valor = self.root.ids.valor.text

            self._escrever_modbus(addr, valor)

            self.root.ids.resultado.text = "Escrito"

        except Exception as e:
            self.root.ids.resultado.text = f"Erro escrita: {e}"

    # ---------------- LÓGICA MODBUS ----------------
    def _ler_modbus(self, addr):

        if self.tipo == "holding":
            return self.modbus.read_holding_register(addr)

        elif self.tipo == "coil":
            return self.modbus.read_coil(addr)

        elif self.tipo == "float":
            return self.modbus.read_float(addr)

        elif self.tipo == "bit":
            return self.modbus.read_bit(addr, 0)

    def _escrever_modbus(self, addr, valor):

        if self.tipo == "holding":
            self.modbus.write_holding_register(addr, int(valor))

        elif self.tipo == "coil":
            self.modbus.write_coil(addr, bool(int(valor)))

        elif self.tipo == "float":
            self.modbus.write_float(addr, float(valor))

        elif self.tipo == "bit":
            self.modbus.write_bit(addr, 0, bool(int(valor)))


AppModbus().run()