# -*- coding: utf-8 -*-
import iztro_py
import iztro_py.i18n as i18n
from datetime import datetime

# 翻译表 (iztro-py v0.3.4 的 i18n.t() 对某些 key 无效)
_S = {'ziweiMaj':'紫微','tianjiMaj':'天机','taiyangMaj':'太阳','wuquMaj':'武曲','tiantongMaj':'天同','lianzhenMaj':'廉贞','tianfuMaj':'天府','taiyinMaj':'太阴','tanlangMaj':'贪狼','jumenMaj':'巨门','tianxiangMaj':'天相','tianliangMaj':'天梁','qishaMaj':'七杀','pojunMaj':'破军','zuofuMin':'左辅','youbiMin':'右弼','wenchangMin':'文昌','wenquMin':'文曲','tiankuiMin':'天魁','tianyueMin':'天钺','huoxingMin':'火星','lingxingMin':'铃星','dikongMin':'地空','dijieMin':'地劫','lucunMin':'禄存','qingyangMin':'擎羊','tuoluoMin':'陀罗','tianmaMin':'天马'}
_B = {'ziEarthly':'子','chouEarthly':'丑','yinEarthly':'寅','maoEarthly':'卯','chenEarthly':'辰','siEarthly':'巳','wuEarthly':'午','weiEarthly':'未','shenEarthly':'申','youEarthly':'酉','xuEarthly':'戌','haiEarthly':'亥'}
def _t(k):
    return _S.get(k) or _B.get(k) or k

# ephem 用于真太阳时计算
import math

def calc_true_solar_time(year, month, day, hour, minute, longitude):
    """用 ephem 计算真太阳时"""
    try:
        import ephem
    except ImportError:
        return None, None, None
    try:
        # 创建 Observer
        obs = ephem.Observer()
        obs.lon = str(longitude)
        obs.lat = "0"  # 纬度不影响真太阳时
        
        # 计算均时差 (equation of time)
        d = ephem.Date(f"{year}/{month}/{day}")
        obs.date = d
        
        # 计算太阳的时角
        sun = ephem.Sun()
        sun.compute(obs)
        eq_time = sun.ra - ephem.Date(d).tuple()  # 简化计算
        
        # 更精确的方法：用 ephem 计算太阳时的偏移
        # 设置观测日期
        obs.date = f"{year}/{month}/{day} {hour}:{minute}:00"
        sun.compute(obs)
        # 真太阳时 = 视太阳时的时角 + 12h
        lst = obs.sidereal_time()
        ha = lst - sun.ra
        true_solar_hour = (float(ha) * 12 / math.pi + 12) % 24
        
        # 经度校正: 每15度经度差 = 1小时, 东八区=120°E
        zone_correction = (longitude - 120) / 15
        adjusted_hour = true_solar_hour + zone_correction
        
        h = int(adjusted_hour)
        m = int((adjusted_hour - h) * 60)
        return h, m, round(adjusted_hour, 4)
    except Exception as e:
        return None, None, None

i18n.set_language("zh-CN")

def create_chart(birth_type, year, month, day, hour, gender, latitude=None, longitude=None, mode="standard"):
    """生成命盘数据"""
    date_str = f"{year}-{month}-{day}"
    
    # 真太阳时修正
    adjusted_time_str = None
    hour_used = hour
    if longitude is not None:
        try:
            true_h, true_m, _ = calc_true_solar_time(year, month, day, hour, 0, float(longitude))
            if true_h is not None:
                hour_used = true_h
                adjusted_time_str = f"{true_h:02d}:{true_m:02d}"
        except:
            pass
    
    try:
        if birth_type == "lunar":
            astrolabe = iztro_py.astro.by_lunar(date_str, hour_used, gender, False, True)
        else:
            astrolabe = iztro_py.astro.by_solar(date_str, hour_used, gender, True)
        
        # 转换为可序列化的字典
        result = {
            "success": True,
            "solar_date": astrolabe.solar_date,
            "lunar_date": astrolabe.lunar_date,
            "chinese_date": astrolabe.chinese_date,
            "five_elements": astrolabe.five_elements_class,
            "zodiac": astrolabe.zodiac,
            "sign": astrolabe.sign,
            "soul": _t(astrolabe.soul),
            "body": _t(astrolabe.body),
            "soul_branch": _t(astrolabe.earthly_branch_of_soul_palace) + "宫","adjusted_time": adjusted_time_str,
            "body_branch": _t(astrolabe.earthly_branch_of_body_palace) + "宫",
            "palaces": [],
            "raw": astrolabe.model_dump()
        }
        
        for p in astrolabe.palaces:
            palace_data = {
                "name": p.translate_name(),
                "name_en": p.name,
                "branch": p.translate_earthly_branch(),
                "stem": p.translate_heavenly_stem(),
                "index": p.index,
                "is_body": p.is_body_palace,
                "is_soul": p.is_original_palace,
                "major_stars": [],
                "minor_stars": [],
                "adjective_stars": [],
                "changsheng12": [],
                "boshi12": []
            }
            
            for s in p.major_stars:
                palace_data["major_stars"].append({
                    "name": s.translate_name(),
                    "brightness": s.brightness,
                    "mutagen": s.mutagen
                })
            
            for s in p.minor_stars:
                palace_data["minor_stars"].append({
                    "name": s.translate_name(),
                    "brightness": s.brightness,
                    "mutagen": s.mutagen
                })
            
            for s in p.adjective_stars:
                palace_data["adjective_stars"].append({
                    "name": s.translate_name() if hasattr(s, "translate_name") else s.name
                })
            
            if hasattr(p, "changsheng12") and p.changsheng12:
                for s in p.changsheng12:
                    palace_data["changsheng12"].append(s.translate_name() if hasattr(s, "translate_name") else str(s))
            
            if hasattr(p, "boshi12") and p.boshi12:
                for s in p.boshi12:
                    palace_data["boshi12"].append(s.translate_name() if hasattr(s, "translate_name") else str(s))
            
            result["palaces"].append(palace_data)
        
        return result
    except Exception as e:
        return {"success": False, "error": str(e)}

def get_horoscope(chart_data, year, month=None, day=None, hour=None):
    """获取运限"""
    try:
        # 从原始数据重建 astrolabe
        # 简化：直接返回运限信息
        return {"success": True, "message": "运限计算需要完整 astrolabe 对象"}
    except Exception as e:
        return {"success": False, "error": str(e)}
