"""Pointer action on the QEMU USB tablet. Coordinates are fractions of screen size."""
import socket,json,sys,time
vm,x,y=sys.argv[1:4]
button=sys.argv[4] if len(sys.argv)>4 else 'left'
s=socket.socket(socket.AF_UNIX)
s.connect(vm+'.qmp')
f=s.makefile('rb')
f.readline()
def command(name,**args):
    s.sendall(json.dumps({'execute':name,'arguments':args}).encode()+b'\n')
    while True:
        reply=json.loads(f.readline())
        if 'error' in reply:raise RuntimeError(reply)
        if 'return' in reply:return reply['return']
command('qmp_capabilities')
m=next(m for m in command('query-mice') if m['absolute'])
command('human-monitor-command',**{'command-line':'mouse_set '+str(m['index'])})
command('input-send-event',events=[dict(type='abs',data=dict(axis=a,value=int(float(v)*32767))) for a,v in zip('xy',[x,y])])
for down in (True,False):
    time.sleep(.15)
    command('input-send-event',events=[dict(type='btn',data=dict(down=down,button=button))])
