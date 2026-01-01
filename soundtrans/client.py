
import socket
import pyaudio
import wave
import struct
 
# 音频参数
FORMAT = pyaudio.paInt16  # 数据格式
CHANNELS = 2              # 单声道
RATE = 44100              # 采样率
CHUNK = 128              # 每个块的帧数
 
# 创建socket并连接服务器
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(('0.0.0.0', 9999))
try:
    # 初始化PyAudio
    p = pyaudio.PyAudio()
    stream = p.open(format=FORMAT, channels=CHANNELS, rate=RATE, output=True, frames_per_buffer=CHUNK)
    print("Playing...")
    while True:
        data = client_socket.recv(CHUNK)
        if not data: break
        stream.write(data)
finally:
    stream.stop_stream()
    stream.close()
    p.terminate()
    client_socket.close()