import socket,time,sys,os
mode=sys.argv[1]
s=socket.socket(socket.AF_UNIX)
s.connect(mode+'.sock')
s.settimeout(.045)
def flush():
    result=b''
    try:
        while part:=s.recv(65536):
            result+=part
    except TimeoutError:pass
    return result.decode(errors='ignore').split('\r\n')[-5:]
flush()
for item in sys.argv[2:]:
    if item.startswith('@'):
        time.sleep(float(item[1:]))
        continue
    if item=="snap":s.settimeout(.22);item='screendump '+os.path.abspath(mode+'.ppm')
    s.sendall((item+'\n').encode())
    lines=flush()
    if len(lines)>2:print(*lines[1:-1])
