"""Generuje src/assets/img/qr-whatsapp.svg (kod QR kanału WhatsApp). Uruchamiać lokalnie po zmianie linku:
pip install segno && python3 tools/make_qr.py
Build na Netlify używa tylko biblioteki standardowej, więc gotowy plik SVG jest w repo (segno nie jest potrzebne przy budowaniu)."""
import io
import segno
URL = "https://whatsapp.com/channel/0029Vb9Q6juCXC3BGKDKEu0m"
buf = io.BytesIO()
segno.make(URL, error="m").save(buf, kind="svg", scale=4, border=4, dark="#000000", light="#FFFFFF", xmldecl=False, svgns=True, nl=False, svgclass=None)
open("src/assets/img/qr-whatsapp.svg", "w").write(buf.getvalue().decode())
print("ok")
