# pattern_service.py
from typing import List

from models.patterns import MPatterns, MPattern
from services.base_service import BaseService

FILTER_FIELD_MAP = {
    0: "PATTERN",
    1: "NOTE",
    2: "TAGS",  # 原代码只写了 0 和 1，这里补全常见情况
}

class PatternService(BaseService):
    async def get_data_by_lang(
        self,
        langid: int,
        filter_str: str = "",
        filter_type: int = 0,
        page: int = None,
        rows: int = None
    ) -> MPatterns:
        """
        获取指定语言的模式列表，支持过滤和分页
        """
        url = f"{self.base_url_api}PATTERNS?filter=LANGID,eq,{langid}&order=PATTERN"

        if filter_str:
            field = FILTER_FIELD_MAP.get(filter_type, "PATTERN")
            encoded_filter = filter_str.replace("%", "%25").replace(",", "%2C")  # 手动编码
            url += f"&filter={field},cs,{encoded_filter}"

        if page is not None and rows is not None:
            url += f"&page={page},{rows}"

        result: MPatterns = await self.http_get(url, MPatterns)

        # Pydantic 已自动构造对象，无需 map 赋值
        return result

    async def get_data_by_id(self, id: int) -> List[MPattern]:
        """
        根据 ID 查询单条记录（返回列表，通常长度为1）
        """
        url = f"{self.base_url_api}PATTERNS?filter=ID,eq,{id}"
        result: MPatterns = await self.http_get(url, MPatterns)
        return result.records  # 已是 MPattern 对象列表

    async def create(self, item: MPattern) -> int:
        """
        创建新记录，返回后端返回的 ID 或影响行数
        """
        url = f"{self.base_url_api}PATTERNS"
        result = await self.http_post(url, item.to_json())
        return int(result)

    async def update(self, item: MPattern) -> int:
        """
        更新记录，返回影响数量
        """
        url = f"{self.base_url_api}PATTERNS/{item.ID}"
        result = await self.http_put(url, item.to_json())
        return int(result)

    async def delete(self, id: int) -> int:
        """
        删除记录，返回删除数量
        """
        url = f"{self.base_url_api}PATTERNS/{id}"
        return await self.http_delete(url)