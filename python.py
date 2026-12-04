import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from tujie import Client

# Register at https://tujie.xinyuocr.xyz and copy keyCode from the console.
# question: 识别图中文本 / 回答图中问题 / 框出正确位置
client = Client("YOUR_KEYCODE")
print(client.predict_path("demo.png"))
