from pymodbus.server import StartTcpServer
from pymodbus.datastore import (
    ModbusSlaveContext,
    ModbusServerContext,
    ModbusSequentialDataBlock,
)
import threading
import time


def update_registers(context):
    """HR[0] 값을 매초 증가"""
    while True:
        slave = context[0]
        hr = slave.getValues(3, 0)  # FC=3 (Holding Register)
        coil = slave.getValues(1, 0)  # FC=1 (Output Coil)

        print('HR: ' + str(hr[0]))
        print('Coil: ' + str(coil[0]))

        hr[0] = (hr[0] + 1) % 10000
        slave.setValues(3, 0, hr)

        time.sleep(1)


def run_server():
    # 초기 레지스터 구성
    store = ModbusSlaveContext(
        di=ModbusSequentialDataBlock(0, [0] * 100),
        co=ModbusSequentialDataBlock(0, [0] * 100),
        hr=ModbusSequentialDataBlock(0, [0] * 100),
        ir=ModbusSequentialDataBlock(0, [0] * 100),
    )

    context = ModbusServerContext(slaves=store, single=True)

    # HR[0] 증가 스레드
    threading.Thread(target=update_registers, args=(context,), daemon=True).start()

    print("Modbus TCP 서버 실행 (port 5020)")
    StartTcpServer(context=context, address=("127.0.0.1", 5020))


if __name__ == "__main__":
    run_server()