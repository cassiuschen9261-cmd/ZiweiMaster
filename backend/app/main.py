# -*- coding: utf-8 -*-
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import os
import sys

# 添加路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.database import init_db, SessionLocal
from app.services.chart_service import create_chart
from app.services.interp_service import get_full_interpretation, get_major_star_detail, MINOR_STAR_DETAIL

app = Flask(__name__, static_folder="../../frontend", static_url_path="")
CORS(app)

# 初始化数据库
@app.before_request
def before_first_request():
    if not hasattr(app, '_db_initialized'):
        init_db()
        app._db_initialized = True

# ================== API 路由 ==================

@app.route("/api/chart", methods=["POST"])
def api_create_chart():
    """排盘"""
    data = request.json
    birth_type = data.get("birth_type", "solar")
    year = data.get("year")
    month = data.get("month")
    day = data.get("day")
    hour = data.get("hour", 6)  # 默认午时
    gender = data.get("gender", "男")
    
    if not all([year, month, day]):
        return jsonify({"success": False, "error": "缺少出生日期"}), 400
    
    result = create_chart(birth_type, year, month, day, hour, gender, latitude, longitude, mode)
    return jsonify(result)

@app.route("/api/chart/<int:chart_id>", methods=["GET"])
def api_get_chart(chart_id):
    """获取保存的命盘"""
    db = SessionLocal()
    try:
        from app.models.models import Chart
        chart = db.query(Chart).filter(Chart.id == chart_id).first()
        if not chart:
            return jsonify({"success": False, "error": "命盘不存在"}), 404
        return jsonify({
            "success": True,
            "id": chart.id,
            "name": chart.name,
            "chart_data": chart.chart_data
        })
    finally:
        db.close()

@app.route("/api/chart", methods=["GET"])
def api_list_charts():
    """列出所有命盘"""
    db = SessionLocal()
    try:
        from app.models.models import Chart
        charts = db.query(Chart).order_by(Chart.created_at.desc()).limit(50).all()
        return jsonify({
            "success": True,
            "charts": [{
                "id": c.id,
                "name": c.name,
                "birth_type": c.birth_type,
                "year": c.year,
                "month": c.month,
                "day": c.day,
                "gender": c.gender,
                "created_at": c.created_at.isoformat() if c.created_at else None
            } for c in charts]
        })
    finally:
        db.close()

@app.route("/api/chart", methods=["POST", "OPTIONS"])
def api_save_chart():
    """保存命盘"""
    if request.method == "OPTIONS":
        return jsonify({"success": True})
    
    data = request.json
    db = SessionLocal()
    try:
        from app.models.models import Chart
        chart = Chart(
            name=data.get("name", "未命名"),
            birth_type=data.get("birth_type", "solar"),
            year=data.get("year"),
            month=data.get("month"),
            day=data.get("day"),
            hour=data.get("hour", 6),
            gender=data.get("gender", "男"),
            chart_data=data.get("chart_data")
        )
        db.add(chart)
        db.commit()
        return jsonify({"success": True, "id": chart.id})
    except Exception as e:
        db.rollback()
        return jsonify({"success": False, "error": str(e)}), 500
    finally:
        db.close()

@app.route("/api/interpret", methods=["POST"])
def api_interpret():
    """获取命盘解读"""
    data = request.json
    chart_data = data.get("chart_data")
    if not chart_data:
        return jsonify({"success": False, "error": "缺少命盘数据"}), 400
    
    result = get_full_interpretation(chart_data)
    return jsonify({"success": True, "interpretation": result})

@app.route("/api/star/<star_name>", methods=["GET"])
def api_get_star(star_name):
    """获取星曜信息"""
    info = get_major_star_detail(star_name) or MINOR_STAR_DETAIL.get(star_name)
    if not info:
        return jsonify({"success": False, "error": "星曜不存在"}), 404
    return jsonify({"success": True, "star": {"name": star_name, "detail": info}})


@app.route("/api/stars", methods=["GET"])
def api_list_stars():
    """列出所有星曜"""
    from app.services.interp_service import STAR_DETAIL, MINOR_STAR_DETAIL
    stars = []
    for name, detail in STAR_DETAIL.items():
        stars.append({"name": name, "type": "major", "detail": detail[:200] + "..."})
    for name, detail in MINOR_STAR_DETAIL.items():
        stars.append({"name": name, "type": "minor", "detail": detail[:200] + "..."})
    return jsonify({"success": True, "stars": stars})

@app.route("/api/patterns", methods=["GET"])
def api_list_patterns():
    """列出所有格局"""
    from app.services.interp_service import get_all_patterns_from_db
    patterns = get_all_patterns_from_db()
    return jsonify({"success": True, "patterns": patterns})

@app.route("/api/interpret_db/<star_name>/<palace_name>", methods=["GET"])
def api_get_interpretation_db(star_name, palace_name):
    """从数据库获取特定解读"""
    from app.services.interp_service import get_interpretation_from_db
    # 先精确匹配，不命中的话去掉末尾"宫"重试
    content = get_interpretation_from_db(star_name, palace_name)
    if not content and palace_name.endswith("宫"):
        content = get_interpretation_from_db(star_name, palace_name[:-1])
    if content:
        return jsonify({"success": True, "content": content})
    return jsonify({"success": False, "error": "未找到该解读"}), 404

@app.route("/api/stats", methods=["GET"])
def api_stats():
    """数据库统计"""
    db = SessionLocal()
    try:
        from app.models.models import Star, Palace, Pattern, Interpretation, Chart
        stats = {
            "stars": db.query(Star).count(),
            "palaces": db.query(Palace).count(),
            "patterns": db.query(Pattern).count(),
            "interpretations": db.query(Interpretation).count(),
            "charts": db.query(Chart).count()
        }
        return jsonify({"success": True, "stats": stats})
    finally:
        db.close()

# ================== 静态文件 ==================

@app.route("/")
def index():
    return send_from_directory(app.static_folder, "index.html")

@app.route("/<path:path>")
def static_files(path):
    return send_from_directory(app.static_folder, path)

# ================== 启动 ==================

if __name__ == "__main__":
    print("=" * 50)
    print("紫微斗数排盘系统")
    print("访问: http://localhost:5000")
    print("=" * 50)
    app.run(host="0.0.0.0", port=5000, debug=True)


# ====================================
# 名人命盘库
# ====================================
try:
    with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "seed", "famous.json"), "r", encoding="utf-8") as f:
        _famous_data = json.load(f)
except:
    _famous_data = []

@app.route("/api/famous", methods=["GET"])
def api_famous():
    """名人列表"""
    cat = request.args.get("category", "")
    if cat:
        return jsonify({"success": True, "data": [p for p in _famous_data if p["cat"] == cat]})
    return jsonify({"success": True, "data": _famous_data})

@app.route("/api/famous/categories", methods=["GET"])
def api_famous_categories():
    cats = sorted(set(p["cat"] for p in _famous_data))
    return jsonify({"success": True, "data": cats})

# ====================================
# 流年/大限 API
# ====================================
@app.route("/api/fortune", methods=["POST"])
def api_fortune():
    """获取运限信息（流年、大限、小限）"""
    data = request.get_json()
    chart_data = data.get("chart_data", {})
    fortune_year = data.get("year", 0)
    
    if not chart_data.get("raw"):
        return jsonify({"success": False, "error": "需要原始排盘数据"})
    
    try:
        raw = chart_data["raw"]
        # 从 raw 重建 astrolabe
        astro = iztro_py.astro.FunctionalAstrolabe(**raw)
        result = {"success": True, "year": fortune_year}
        
        # 大限
        try:
            decade = astro.decade_fortune(fortune_year)
            result["decade"] = {
                "age_range": decade.age_range if hasattr(decade, 'age_range') else str(decade),
                "palace": decade.palace.translate_name() if hasattr(decade, 'palace') else str(decade),
            }
        except:
            result["decade"] = {"error": "大限计算失败"}
        
        # 流年
        try:
            yearly = astro.yearly_fortune(fortune_year)
            result["yearly"] = {
                "age": yearly.age if hasattr(yearly, 'age') else str(yearly),
                "palace": yearly.palace.translate_name() if hasattr(yearly, 'palace') else str(yearly),
            }
        except:
            result["yearly"] = {"error": "流年计算失败"}
        
        return jsonify(result)
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})

# ====================================
# 命盘导出 JSON
# ====================================
@app.route("/api/export", methods=["POST"])
def api_export():
    data = request.get_json()
    chart_data = data.get("chart_data", {})
    format_type = data.get("format", "json")
    
    if format_type == "json":
        return jsonify({"success": True, "data": chart_data, "format": "json"})
    
    return jsonify({"success": False, "error": f"Unsupported format: {format_type}"})
