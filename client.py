"""HTTP client for the Tujie image and captcha recognition API."""

from __future__ import annotations

import base64
from pathlib import Path
from typing import Any, Iterable, Mapping, Union
from urllib.parse import urlsplit, urlunsplit

import requests

DEFAULT_ENDPOINT = "https://tujie.xinyuocr.xyz/api/qrcode/predict"
QUESTION_TEXT = "识别图中文本"
QUESTION_ANSWER = "回答图中问题"
QUESTION_BOX = "框出正确位置"


class TujieError(RuntimeError):
    def __init__(self, code: int, message: str, payload: Mapping[str, Any]):
        super().__init__(f"{code} {message}".strip())
        self.code = code
        self.message = message
        self.payload = dict(payload)


def _strip_data_uri(value: str) -> str:
    marker = "base64,"
    if value.startswith("data:") and marker in value[:80]:
        return value.split(marker, 1)[1]
    return value


class Client:
    def __init__(self, key_code: str, endpoint: str = DEFAULT_ENDPOINT, timeout: float = 60):
        if not key_code or key_code == "YOUR_KEYCODE":
            raise ValueError("key_code is required")
        self.key_code = key_code
        self.endpoint = endpoint
        self.timeout = timeout
        self._session = requests.Session()

    def predict_path(self, path: Union[str, Path], question: str = QUESTION_TEXT, model_name: str = "普通模型") -> str:
        result = self.predict_bytes(Path(path).read_bytes(), question=question, model_name=model_name)
        return str(result.get("msg") or "")

    def predict_bytes(self, data: bytes, question: str = QUESTION_TEXT, model_name: str = "普通模型") -> dict:
        image = base64.b64encode(data).decode("ascii")
        return self.predict(image, question=question, model_name=model_name)

    def predict(self, base64_image: str, question: str = QUESTION_TEXT, model_name: str = "普通模型") -> dict:
        return self._call({
            "base64Image": _strip_data_uri(base64_image),
            "modelName": model_name,
            "keyCode": self.key_code,
            "question": question,
        })

    def predict_images(self, paths: Iterable[Union[str, Path]], question: str = QUESTION_ANSWER, model_name: str = "普通模型") -> dict:
        imgs = [base64.b64encode(Path(path).read_bytes()).decode("ascii") for path in paths]
        return self._call({
            "imgs": imgs,
            "modelName": model_name,
            "keyCode": self.key_code,
            "question": question,
        })

    def predict_gif(self, path: Union[str, Path], question: str = QUESTION_ANSWER, model_name: str = "普通模型") -> dict:
        gif = base64.b64encode(Path(path).read_bytes()).decode("ascii")
        return self._call({
            "gif": gif,
            "modelName": model_name,
            "keyCode": self.key_code,
            "question": question,
        })

    def balance(self) -> dict:
        parts = urlsplit(self.endpoint)
        url = urlunsplit((parts.scheme, parts.netloc, "/api/qrcode/balance", "", ""))
        response = self._session.get(url, params={"keyCode": self.key_code}, timeout=self.timeout)
        response.raise_for_status()
        data = response.json()
        success = data.get("Success", data.get("success"))
        if success is False:
            message = data.get("Error") or data.get("error") or "balance failed"
            raise TujieError(0, str(message), data)
        return data

    def _call(self, payload: dict) -> dict:
        response = self._session.post(self.endpoint, json=payload, timeout=self.timeout)
        response.raise_for_status()
        data = response.json()
        code = int(data.get("errCode") or 0)
        if code != 0:
            raise TujieError(code, str(data.get("err") or ""), data)
        return data
