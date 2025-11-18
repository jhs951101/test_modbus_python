from pymodbus.client import ModbusTcpClient
import time

def run_client():
    client = ModbusTcpClient("127.0.0.1", port=5020)

    if not client.connect():
        print("서버 연결 실패")
        return

    toggle = 0

    while True:
        # (1) Holding Register 0 읽기
        rr = client.read_holding_registers(0, 1, unit=1)
        if rr.isError():
            print("HR 읽기 실패:", rr)
        else:
            pass
            #print("[READ] HR[0] =", rr.registers[0])

        # (2) Coil[0] 쓰기
        toggle = 1 - toggle
        wr = client.write_coil(0, toggle, unit=1)
        if wr.isError():
            print("Coil 쓰기 실패:", wr)
        else:
            pass
            #print("[WRITE] Coil[0] =", toggle)

        '''
        # (3) Coil 다시 읽기
        rc = client.read_coils(0, 1, unit=1)
        if not rc.isError():
            print("[READ] Coil[0] =", rc.bits[0])
        '''

        print("-" * 30)
        time.sleep(1)

    client.close()


if __name__ == "__main__":
    run_client()