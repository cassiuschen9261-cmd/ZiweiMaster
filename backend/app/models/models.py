# -*- coding: utf-8 -*-
from sqlalchemy import Column, Integer, String, Text, JSON, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from ..core.database import Base

class Star(Base):
    """星曜基础信息"""
    __tablename__ = "stars"
    id = Column(Integer, primary_key=True)
    name = Column(String(20), unique=True, nullable=False, comment="星名")
    star_type = Column(String(20), comment="类型：major/minor/adjective/changsheng/boshi")
    five_element = Column(String(10), comment="五行属性")
    yin_yang = Column(String(5), comment="阴阳")
    category = Column(String(50), comment="分类标签")
    brightness_desc = Column(Text, comment="庙旺利陷描述")
    nature = Column(Text, comment="性质简述")
    detail = Column(Text, comment="详细解读")
    source = Column(String(100), comment="资料来源")

class Palace(Base):
    """宫位基础信息"""
    __tablename__ = "palaces"
    id = Column(Integer, primary_key=True)
    name = Column(String(10), unique=True, nullable=False, comment="宫名")
    sequence = Column(Integer, comment="顺序(命宫=0)")
    life_domain = Column(String(50), comment="人生领域")
    base_desc = Column(Text, comment="基本描述")

class Interpretation(Base):
    """星曜入宫解读"""
    __tablename__ = "interpretations"
    id = Column(Integer, primary_key=True)
    star_name = Column(String(20), nullable=False, index=True)
    palace_name = Column(String(10), nullable=False, index=True)
    brightness = Column(String(10), comment="亮度条件")
    gender = Column(String(5), comment="性别条件")
    content = Column(Text, nullable=False, comment="解读内容")
    source = Column(String(100), comment="资料来源")

class Pattern(Base):
    """格局"""
    __tablename__ = "patterns"
    id = Column(Integer, primary_key=True)
    name = Column(String(50), unique=True, nullable=False)
    condition = Column(JSON, comment="触发条件(JSON)")
    content = Column(Text, comment="格局解读")
    level = Column(String(10), comment="吉凶等级")
    source = Column(String(100))

class Chart(Base):
    """命盘历史"""
    __tablename__ = "charts"
    id = Column(Integer, primary_key=True)
    name = Column(String(100), comment="姓名/备注")
    birth_type = Column(String(10), default="solar", comment="阳历/农历")
    year = Column(Integer)
    month = Column(Integer)
    day = Column(Integer)
    hour = Column(Integer, comment="时辰索引0-12")
    gender = Column(String(5))
    chart_data = Column(JSON, comment="完整命盘数据")
    created_at = Column(DateTime, default=datetime.utcnow)
