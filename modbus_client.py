from pyModbusTCP.client import ModbusClient
import struct


class ModbusClientWrapper:

    def __init__(self):
        self.client = ModbusClient()
        self.connected = False

    def connect(self, ip, port):
        self.client.host = ip
        self.client.port = port
        self.connected = self.client.open()
        return self.connected

    def close(self):
        self.client.close()
        self.connected = False

    # ---------- HOLDING REGISTER ----------
    def read_holding_register(self, addr):
        return self.client.read_holding_registers(addr, 1)[0]

    def write_holding_register(self, addr, value):
        return self.client.write_single_register(addr, value)

    # ---------- COIL ----------
    def read_coil(self, addr):
        return self.client.read_coils(addr, 1)[0]

    def write_coil(self, addr, value):
        return self.client.write_single_coil(addr, value)

    # ---------- FLOAT (2 registers) ----------
    def read_float(self, addr):
        regs = self.client.read_holding_registers(addr, 2)
        if not regs:
            return None

        return struct.unpack('>f', struct.pack('>HH', *regs))[0]

    def write_float(self, addr, value):
        regs = struct.unpack('>HH', struct.pack('>f', value))
        self.client.write_multiple_registers(addr, list(regs))

    # ---------- BITS ----------
    def read_bit(self, addr, bit):
        reg = self.read_holding_register(addr)
        return (reg >> bit) & 1

    def write_bit(self, addr, bit, value):
        reg = self.read_holding_register(addr)

        if value:
            reg |= (1 << bit)
        else:
            reg &= ~(1 << bit)

        self.write_holding_register(addr, reg)