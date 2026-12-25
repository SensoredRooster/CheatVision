import os, sys
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1]))
from PySide6.QtWidgets import QApplication
app = QApplication([])
from src.ui.control_bar import ControlBar
bar = ControlBar()
bar.resize(1280, 44)
bar.show()
app.processEvents()
hits = []
bar.supportRequested.connect(lambda: hits.append(1))
btn = bar.send_to_dev_btn
assert btn.text() == "SEND TO DEV"
btn.click()
assert hits == [1], hits
lay = bar.layout()
order = [lay.itemAt(i).widget() for i in range(lay.count()) if lay.itemAt(i).widget() is not None]
print("order:", [getattr(w, "text", lambda: "")() for w in order])
print("support geom", bar.support_btn.geometry(), "send geom", btn.geometry(), "visible", btn.isVisible())
assert btn.geometry().left() >= bar.support_btn.geometry().right()
assert btn.isVisible() and btn.geometry().right() <= bar.width()
print("CheatVision top-bar Send to Dev OK")
