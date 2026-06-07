# -*- coding: utf-8 -*-
import os

BASE_DIR = r"C:\Users\94725\Desktop\Project\ZiweiMaster\\backend"
DATA_DIR = os.path.join(BASE_DIR, "data")
DATABASE_URL = "sqlite:///" + os.path.join(DATA_DIR, "ziwei.db").replace("\\\\", "/")
SECRET_KEY="ziwei_secret_key_2024"

# 星曜类型
STAR_TYPES = {
    "major": "主星",
    "minor": "辅星", 
    "adjective": "杂曜",
    "changsheng": "长生星",
    "boshi": "博士星"
}

# 宫位名映射（英文→中文）
PALACE_NAMES = {
    "soulPalace": "命宫", "siblingsPalace": "兄弟", "spousePalace": "夫妻",
    "childrenPalace": "子女", "wealthPalace": "财帛", "healthPalace": "疾厄",
    "surfacePalace": "迁移", "friendsPalace": "仆役", "careerPalace": "官禄",
    "propertyPalace": "田宅", "spiritPalace": "福德", "parentsPalace": "父母"
}

# 四化
FOUR_HUA = {
    "甲": {"禄": "廉贞", "权": "破军", "科": "武曲", "忌": "太阳"},
    "乙": {"禄": "天机", "权": "天梁", "科": "紫微", "忌": "太阴"},
    "丙": {"禄": "天同", "权": "天机", "科": "文昌", "忌": "廉贞"},
    "丁": {"禄": "太阴", "权": "天同", "科": "天机", "忌": "巨门"},
    "戊": {"禄": "贪狼", "权": "太阴", "科": "右弼", "忌": "天机"},
    "己": {"禄": "武曲", "权": "贪狼", "科": "天梁", "忌": "文曲"},
    "庚": {"禄": "太阳", "权": "武曲", "科": "太阴", "忌": "天同"},
    "辛": {"禄": "巨门", "权": "太阳", "科": "文曲", "忌": "文昌"},
    "壬": {"禄": "天梁", "权": "紫微", "科": "左辅", "忌": "武曲"},
    "癸": {"禄": "破军", "权": "巨门", "科": "太阴", "忌": "贪狼"}
}
