import socket
import pyaudio
import wave
import struct
 
    
# 音频参数
FORMAT = pyaudio.paInt16  # 数据格式
CHANNELS = 2              # 单声道
RATE = 44100              # 采样率
CHUNK = 128              # 每个块的帧数
 
# 创建socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(('0.0.0.0', 9999))
server_socket.listen(1)
print("Waiting for connection...")
connection, client_address = server_socket.accept()
try:
    print('Connection from', client_address)
    # 初始化PyAudio
    p = pyaudio.PyAudio()
    device_count = p.get_device_count()
    a=-1
    for i in range(device_count):
        device_info = p.get_device_info_by_index(i)
        if device_info['name'] == '立体声混音' and device_info['hostApi'] == 0:
            a=i
        print(f"device{i}:{device_info}")
    print(a)
    stream = p.open(input_device_index=a,format=FORMAT, channels=CHANNELS, rate=RATE, input=True, frames_per_buffer=CHUNK)
    print("Recording...")
    while True:
        data = stream.read(CHUNK)
        if not data: break
        connection.sendall(data)
    stream.stop_stream()
    stream.close()
    p.terminate()
finally:
    connection.close()
    server_socket.close()