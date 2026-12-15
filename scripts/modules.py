"""Copy an allowlist and its dependency closure. Keep host storage drivers out."""
from pathlib import Path
import shutil,sys
k=next(Path('kernel/lib/modules').iterdir())
out=Path(sys.argv[1])/'lib/modules'/k.name
out.mkdir(parents=True,exist_ok=True)
for f in k.glob('modules.builtin*'):
    shutil.copy(f,out)
shutil.copy(k/'modules.order',out)
deps={}
for l in (k/'modules.dep').read_text().splitlines():
    p,ds=l.split(':')
    deps[p]=ds.split()
names={Path(p).name.split('.')[0]:p for p in deps}
def copy(p):
    dest=out/p
    if dest.exists():return
    dest.parent.mkdir(parents=True,exist_ok=True)
    shutil.copy(k/p,dest)
    for dep in deps[p]:copy(dep)
for n in """i915 xe bochs virtio-gpu vmwgfx qxl virtio_pci
xhci-pci xhci-hcd uhci-hcd ehci-hcd ehci-pci ohci-hcd ohci-pci
usbhid hid-generic psmouse evdev mousedev button i2c-hid-acpi
e1000 e1000e r8169 igc virtio_net usbnet cdc_ether r8152 asix ax88179_178a""".split():
    if n in names:copy(names[n])
    else:print('Not modular:',n)
for p in deps:
    if p.startswith('kernel/drivers/hid/'):copy(p)
assert all((out/names[n]).exists() for n in ('i915','usbhid','evdev','xhci-pci'))
assert not any((out/'kernel/drivers'/d).exists() for d in ('ata','nvme','scsi','usb/storage'))
