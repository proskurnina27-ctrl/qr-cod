import qrcode
from qrcode import make
from datetime import datetime


now = datetime.now()
now = str(now)
now = now.replace(" ", "_")
now = now.replace(".", "_")
now = now.replace(":", "_")
a = input ("Ссылка:")
b = make(a)
pp = "qrcode-" + now+ ".png"
b.save(pp)