# 图界 Tujie

验证码识别、图片识别的 Python 客户端。

- 官网：https://tujie.xinyuocr.xyz
- 在线试用：https://tujie.xinyuocr.xyz/predict2
- 价格：https://tujie.xinyuocr.xyz/numbers

图片传给接口，文字或点击坐标在 `msg`。`errCode == 0` 表示成功。

给自动化测试、数据采集、批量录入里需要读图的步骤用。

## 安装

```bash
pip install "tujie @ git+https://github.com/xinyujituan/tujie-ai.git"
```

需要 Python 3.8 及以上。

## 调用

先在官网注册，从控制台复制 `keyCode`。

```python
from tujie import Client

client = Client("你的keyCode")

print(client.predict_path("demo.png"))  # 识别图中文本
print(client.predict_path("demo.png", question="回答图中问题"))
print(client.predict_path("demo.png", question="框出正确位置"))
print(client.balance())
```

`model_name` 用 `普通模型` 或 `免费模型`。多张图用 `predict_images`，GIF 用 `predict_gif`。base64 不要带 `data:image/...;base64,` 前缀。

## 接口

| 项 | 值 |
| --- | --- |
| 地址 | `POST https://tujie.xinyuocr.xyz/api/qrcode/predict` |
| 图片 | `base64Image`，多图用 `imgs`，GIF 用 `gif` |
| 模型 | `modelName`：`普通模型` 或 `免费模型` |
| 问题 | `识别图中文本` / `回答图中问题` / `框出正确位置` |
| 密钥 | `keyCode` |
| 成功 | `errCode == 0`，结果在 `msg` |
| 失败 | `errCode != 0`，原因在 `err`。`2003` 表示超过每分钟次数，等一下再请求 |
| 余额 | `GET https://tujie.xinyuocr.xyz/api/qrcode/balance?keyCode=`，看 `Success` 和 `Data` |

Node.js、C#、Java 的最小示例在 [examples](examples)。

## 价格

按次计费，见 [价格说明](https://tujie.xinyuocr.xyz/numbers)。

## English

Tujie is an HTTP API for image and captcha recognition: text, click coordinates, questions, and GIF. This repository is the Python client.

```python
from tujie import Client
client = Client("YOUR_KEY_CODE")
print(client.predict_path("demo.png"))
```

Website: https://tujie.xinyuocr.xyz

## 联系

QQ：855902642 · 微信：q77254558 · [联系 / 举报](https://tujie.xinyuocr.xyz/tipoffs)
