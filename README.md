<div align="center">

# 紫微斗数 · 专业排盘系统

<img src="https://img.shields.io/badge/Python-3.11-blue" alt="Python"/>
<img src="https://img.shields.io/badge/Flask-3.0-lightgrey" alt="Flask"/>
<img src="https://img.shields.io/badge/iztro--py-0.3.4-green" alt="iztro-py"/>
<img src="https://img.shields.io/badge/license-MIT-yellow" alt="License"/>

</div>

**基于 iztro-py 排盘库 + Flask 后端 + 纯 HTML 前端的紫微斗数专业排盘与解读系统。**

---

## ✨ 功能特点

| 功能 | 说明 |
|---|---|
| ✅ **完整排盘** | 阳历/农历输入，自动生成十二宫命盘 |
| ✅ **14 主星 + 辅星 + 杂曜** | 庙旺陷亮度、四化标记（禄/权/科/忌） |
| ✅ **传统 4×4 命盘** | 12 地支宫格 + 中宫（五行局/生肖/命主身主） |
| ✅ **详细解读** | 14 主星 × 12 宫共 **182 条**详细解读 |
| ✅ **格局检测** | 31 个格局自动识别（火贪格/铃贪格/紫府同宫等） |
| ✅ **生年四化** | 化禄/权/科/忌 完整分析 |
| ✅ **宫位弹窗** | 点击宫位显示该宫主星深层解读 |
| ✅ **命盘历史** | SQLite 自动保存排盘记录 |
| ✅ **纯 HTML 前端** | 无框架，零构建，即开即用 |

## 📦 快速开始

```bash
# 1. 安装依赖
cd backend
pip install -r requirements.txt

# 2. 初始化数据库（首次运行）
python setup_db.py

# 3. 启动服务
python run.py

# 4. 浏览器打开
open http://127.0.0.1:5000
```

> Windows 用户可直接双击 **`start.bat`** 一键启动。

## 📁 项目结构

```
ZiweiMaster/
├── backend/
│   ├── app/
│   │   ├── main.py              # Flask 入口 + API 路由
│   │   ├── core/
│   │   │   ├── config.py        # 四化表 + 宫位名
│   │   │   └── database.py      # SQLite 数据库
│   │   ├── models/models.py     # SQLAlchemy 模型
│   │   └── services/
│   │       ├── chart_service.py # iztro-py 排盘
│   │       └── interp_service.py# 解读引擎
│   ├── data/
│   │   ├── seed/                # 种子数据 (GitHub 开源 + PDF 提取)
│   │   └── ziwei.db             # SQLite 数据库
│   ├── run.py                   # 启动入口
│   ├── setup_db.py              # 数据库初始化
│   └── requirements.txt         # 依赖
├── frontend/
│   └── index.html               # 纯 HTML 前端
├── data/                        # 专业紫微资料 (PDF)
│   └── 紫微斗数/                 # 55 份专业文档
├── start.bat                    # Windows 一键启动
├── .gitignore
└── README.md
```

## 🔧 技术栈

- **排盘核心**: [iztro-py](https://github.com/SylarLong/iztro) v0.3.4
- **后端**: Python 3.11 + Flask 3.0 + SQLAlchemy 2.0
- **数据库**: SQLite（零配置）
- **前端**: 纯 HTML + CSS + JavaScript（无框架）

## 📚 数据来源

| 来源 | 内容 | 数量 |
|---|---|---|
| [iztro](https://github.com/SylarLong/iztro) | 排盘算法 + 星曜翻译 | 14主星+14辅星+44杂曜 |
| [Renhuai123/ziwei-doushu](https://github.com/Renhuai123/ziwei-doushu) | 格局库 + 四化表 + 天纪倪海厦解读 | 31格局 + 四化数据 |
| 紫微斗数大全·令东来 | 逐星逐宫详细解读 | 326K字 |
| 大德山人紫微斗数精成 | 系统化命理讲解 | 700K字 |
| 紫云星情 | 星情专著 | 17K字 |
| 朱云山-南北派断诀 | 实战断诀 | 138K字 |
| 其他 49 份 PDF | 综合案例 + 小星 + 四化 + 星情断吉凶 | 180万字 |

## 📊 API 接口

| 方法 | 路径 | 说明 |
|---|---|---|
| `POST` | `/api/chart` | 排盘 |
| `POST` | `/api/interpret` | 解读 |
| `GET` | `/api/interpret_db/<星>/<宫>` | 数据库查询解读 |
| `GET` | `/api/stars` | 星曜列表 |
| `GET` | `/api/patterns` | 格局列表 |
| `GET` | `/api/stats` | 数据库统计 |

**排盘请求示例:**
```json
{
  "birth_type": "solar",
  "year": 1990,
  "month": 1,
  "day": 1,
  "hour": 6,
  "gender": "男"
}
```

## 🗺️ 路线图

- [ ] 添加 AI 解读接口（预留 `/api/interpret/chart/{id}/ai`）
- [ ] 流年/大限/小限动态叠盘
- [ ] 在线用户系统 + 命盘收藏
- [ ] 经纬度/真太阳时校正
- [ ] 命盘导出（图片/PDF/JSON）
- [ ] 名人命盘库
- [ ] 倪海厦天纪派排盘模式切换

## 📄 许可证

MIT License

## 🙏 致谢

- [SylarLong/iztro](https://github.com/SylarLong/iztro) — 紫微斗数排盘库
- [Renhuai123/ziwei-doushu](https://github.com/Renhuai123/ziwei-doushu) — 倪海厦天纪解读
- 令东来、大德山人、紫云、朱云山等紫微斗数前辈
