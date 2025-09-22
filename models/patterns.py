# models.py
from pydantic import BaseModel, Field
from typing import List, Any

class MPattern(BaseModel):
    id: int = Field(
        default=0,
        validation_alias='ID',
        # 序列化时排除 ID 字段
        exclude=True
    )
    langid: int = Field(default=0, validation_alias='LANGID', serialization_alias='LANGID')
    pattern: str = Field(default="", validation_alias='PATTERN', serialization_alias='PATTERN')
    tags: str = Field(default="", validation_alias='TAGS', serialization_alias='TAGS')
    title: str = Field(default="", validation_alias='TITLE', serialization_alias='TITLE')
    url: str = Field(default="", validation_alias='URL', serialization_alias='URL')

    class Config:
        from_attributes = True  # 支持 ORM
        populate_by_name = True  # 允许通过属性名初始化（可选）

    # 兼容 fromJson / toJson 风格（可选，更 Dart 风）
    @classmethod
    def from_json(cls, data: dict) -> 'MPattern':
        return cls(**data)

    def to_json(self) -> dict:
        """
        转为 JSON 字典，用于 POST/PUT 请求
        自动排除 ID 字段
        """
        return self.model_dump(by_alias=True, exclude={'id'})


class MPatterns(BaseModel):
    records: List[MPattern] = []
    results: int = 0

    class Config:
        from_attributes = True