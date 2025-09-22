import asyncio
from typing import Any, TypeVar, Generic
import httpx

# 泛型类型 T
T = TypeVar('T')

class BaseService:
    def __init__(self, base_url_api: str = "https://zwvista.com/lolly/api.php/records/",
                       base_url_sp: str = "https://zwvista.com/lolly/sp.php/"):
        self.base_url_api = base_url_api
        self.base_url_sp = base_url_sp
        # 使用 AsyncClient，支持 keep-alive 提高性能
        self.client = httpx.AsyncClient()

    async def close(self):
        """关闭客户端连接"""
        await self.client.aclose()

    async def http_get(self, url: str) -> dict:
        """GET 请求，返回 JSON 对象（dict）"""
        full_url = url if url.startswith("http") else self.base_url_api + url
        print(f"[RestApi] GET: {full_url}")
        response = await self.client.get(full_url)
        response.raise_for_status()  # 类似 JS 抛错，非 2xx 会抛异常
        return response.json()

    async def http_post(self, url: str, body: dict | None = None) -> dict:
        """POST 请求，发送 JSON 数据"""
        full_url = url if url.startswith("http") else self.base_url_api + url
        print(f"[RestApi] POST: {full_url} BODY: {body}")
        headers = {"Content-Type": "application/json"}
        response = await self.client.post(full_url, json=body, headers=headers)
        response.raise_for_status()
        try:
            return response.json()
        except httpx.DecodingError:
            return {"raw": response.text}

    async def http_put(self, url: str, body: dict | None = None) -> dict:
        """PUT 请求"""
        full_url = url if url.startswith("http") else self.base_url_api + url
        print(f"[RestApi] PUT: {full_url} BODY: {body}")
        headers = {"Content-Type": "application/json"}
        response = await self.client.put(full_url, json=body, headers=headers)
        response.raise_for_status()
        try:
            return response.json()
        except httpx.DecodingError:
            return {"raw": response.text}

    async def http_delete(self, url: str) -> int:
        """DELETE 请求，返回删除数量（假设后端返回可转为整数的文本）"""
        full_url = url if url.startswith("http") else self.base_url_api + url
        print(f"[RestApi] DELETE: {full_url}")
        response = await self.client.delete(full_url)
        response.raise_for_status()
        try:
            text = response.text.strip()
            return int(text) if text.isdigit() else len(text)
        except ValueError:
            return 0