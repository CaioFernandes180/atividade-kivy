from pyModbusTCP.server import DataBank, ModbusServer
import random
from time import sleep


class ServidorMODBUS:
    def __init__(self, host_ip="0.0.0.0", port=5020):
        self._db = DataBank()
        self._server = ModbusServer(
            host=host_ip,
            port=port,
            no_block=True,
            data_bank=self._db
        )

    def run(self):
        try:
            self._server.start()
            print("Servidor MODBUS em execução")

            while True:
                self._db.set_holding_registers(
                    1000,
                    [random.randrange(380, 420)]
                )

                print("Holding Register 1000:",
                      self._db.get_holding_registers(1000))

                sleep(1)

        except Exception as e:
            print("Erro:", e)


if __name__ == "__main__":
    servidor = ServidorMODBUS()
    servidor.run()