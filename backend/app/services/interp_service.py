# -*- coding: utf-8 -*-
"""紫微斗数解读引擎"""

STAR_DETAIL = {
    "紫微": """
【紫微星】帝星 · 官禄主 · 属土

紫微星是群星之首，好比皇帝坐在龙椅上。命宫有紫微的人，天生带一种"我就是主角"的气质。

性格特质：
这类人从小就有主见，不喜欢别人指手画脚。做事情喜欢掌控全局，讨厌被人牵着鼻子走。
有领导欲，但紫微的领导不是那种大声吆喝的领导，而是"我往这一站，你们自然以我为中心"的气场。

优点：有主见、稳重、顾全大局、领导能力强、不随波逐流。
缺点：自尊心太强，有时过于主观，听不进不同意见。容易犯"高处不胜寒"的毛病。

事业：适合管理层、公务员、大企业高管。紫微喜欢当"一把手"。创业适合做品牌型的企业。

感情：男命紫微，太太通常比较能干有帮夫运。但紫微男有时大男子主义。女命紫微能力不输男性，但婚姻容易"高不成低不就"。

喜忌：最喜左辅右弼相伴，好比皇帝有宰相。怕独坐——"孤君在野"，有志难伸。
""",

    "天机": """
【天机星】智慧之星 · 兄弟主 · 属木

天机是紫微斗数里的"最强大脑"。脑子转得极快，别人还在想第一步，他已经想到第五步了。

性格特质：心思细密、反应敏捷、善于观察分析。天机人闲不住脑子。善于谋划筹策，适合需要动脑的工作。
缺点是想太多——"我再想想""还没想清楚"成了口头禅，容易聪明反被聪明误。

事业：适合策划、咨询、研究、编程等需要脑力的工作。不适合体力活，也不适合需要快速决策不能反悔的事。

感情：心思太细容易对伴侣要求高。男命天机太太最好开朗一点。女命天机敏感多思，需能理解她内心世界的伴侣。
""",

    "太阳": """
【太阳星】光明之星 · 中天主星 · 属火

太阳就是天上的太阳，照亮别人。命宫有太阳的人天生热情开朗，有正义感，路见不平就想拔刀相助。

关键点：太阳喜欢白天出生（卯时至申时），不喜欢晚上出生。白天出生的太阳光芒万丈事业顺遂；
晚上出生的太阳等于"日落西山"，一生比较奔波劳碌。

事业：适合需要曝光度的行业——销售、讲师、演艺、公关、公益事业。不适合幕后工作。

感情：男命太阳是大男人，对家庭有责任感。女命太阳能力强事业心重，但太阳光芒太强老公会觉得被压制。
""",

    "武曲": """
【武曲星】财星 · 将星 · 属金

武曲是"财神爷"下凡也是"大将军"坐镇。天生和钱有缘，做事风格干脆利落。

性格：性刚果决不拖泥带水，说话做事直来直去——"行就行不行就不行"。执行力极强，但也因太直接有时得罪人。

武曲是正财星，管的是通过努力挣来的钱。所以不适合投机取巧，适合一步一个脚印积累财富。

事业：金融、银行、会计、军警、工程制造。武曲是实干家。

感情：男命武曲对太太"实在"——不太会说甜言蜜语但钱和东西不会少。女命武曲刚强能干，需注意不要太强势。
""",

    "天同": """
【天同星】福气之星 · 福德主 · 属水

天同是最能"享福"的一颗星。命宫有天同的人自带福气，走到哪儿都有人照顾。

性格温和善良，不喜欢争。口头禅是"算了算了""没关系"。喜欢安逸舒适的生活，有时显得懒散，但这是福气——不是每个人都能"躺着也舒服"的。

事业：适合文职、服务行业、教育、医疗等不太竞争激烈的领域。不适合创业打硬仗。

感情：男命天同温柔体贴是暖男。女命天同有福气婚姻通常不错——但不要太被动。
""",

    "廉贞": """
【廉贞星】杀星 · 官禄主 · 属火

廉贞是一颗复杂的星。有才华有冲劲但也容易惹是非。命宫有廉贞的人一生不会太平淡——要么轰轰烈烈成功，要么在挫折中反复折腾。

性格：鬼才型聪明，有才艺有创意。但性情刚烈容易冲动。化忌时才华变固执冲劲变是非。

事业：适合创意、设计、艺术、演艺、法律、调查等需要"出奇制胜"的行业。是最好的刑事侦探星。

感情：感情主动但也容易来得快去得快。女命廉贞魅力强桃花多但感情路可能比较曲折。
""",

    "天府": """
【天府星】财库之星 · 南斗主令 · 属土

天府是一座"金库"，稳重而富足。命宫有天府的人给人第一印象就是"靠得住"。

性格稳重保守善于守成。不喜欢冒险——不是胆小是觉得没必要。宽厚包容不急不躁。

注意：天府不能"空库"——如果没有吉星相佐尤其是禄存化禄，就是"空库"，看起来有实则无。

事业：适合管理、财务、行政、房地产等稳扎稳打的行业。做不了快钱生意但长线经营是高手。

感情：男命天府太太通常比较贤惠。女命天府端庄大方是好太太。但在感情上比较被动。
""",

    "太阴": """
【太阴星】月亮 · 财星 · 母星/妻星 · 属水

太阴就是月亮——温柔细腻有美感。感情丰富内心世界很细腻。

太阴人不需要别人说就能感受到对方的心情。这种敏感度是做艺术、心理、服务的天赋。

太阴喜欢晚上出生（酉时至寅时），不喜欢白天。晚上出生好比明月当空，温柔有力量；白天好比白天的月亮——看不见但也在那里。

事业：艺术、设计、美容、心理、服务、财务等需要"精细"的工作。太阴也是偏财星。

感情：男命太阴太太通常漂亮温柔。女命太阴女人味十足异性缘好婚姻通常幸福。
""",

    "贪狼": '''
【贪狼星】桃花星 · 欲望之星 · 属水木

贪狼是紫微斗数里最有魅力的一颗星。命宫有贪狼的人天生有"吸粉"的能力。

性格：多才多艺善于交际人缘超好。贪狼人有一种特殊的魅力让人忍不住想接近。爱好广泛什么都会一点，但也因爱好太广有时"样样通样样松"。

贪狼的"贪"不是贪财——是"贪多""贪玩""贪体验"。追求新鲜感，不喜欢被束缚。

事业：适合需要人际交往的行业——公关、销售、演艺、娱乐、酒店、旅游。

格局：贪狼+火星同宫=火贪格，横发横破。贪狼+铃星同宫=铃贪格，同样横发但比火贪稳定。

感情：桃花满天飞。异性缘极好但感情上也容易"多"——不是故意花心，是吸引力太强选择太多。
''',

    "巨门": '''
【巨门星】口舌之星 · 属水

巨门是紫微斗数里最有"口才"的一颗星。嘴巴是最大的武器——用好了可以当律师主持人销售冠军；用不好就成了是非的源头。

性格：善于言辞逻辑清晰口才出众。特别善于发现问题和指出问题。有怀疑精神不会轻易相信别人。

事业：最适合律师、教师、销售、主持人、咨询顾问。做需要"怼人"的工作特别合适——辩论、维权、投诉处理。

感情：吵架时条理清晰让对方无话可说，但这不等于感情好。化忌的巨门尤其要注意——口舌变成仇恨是非变成官司。
''',

    "天相": '''
【天相星】印星 · 官禄主 · 属水

天相是"宰相"之星。天生是辅佐型人才——不是做皇帝的料，但做二把手绰绰有余。

性格：为人正直公正有正义感。做事讲规矩讲原则——"该怎样就怎样不能乱来"。分寸感极好。

事业：最适合公务员、管理层、行政、法务、审计等需要"讲规矩"的岗位。

感情：男命天相稳重可靠。女命天相端庄大方顾家。但有时太理性缺乏浪漫。
''',

    "天梁": '''
【天梁星】荫星 · 寿星 · 父母主 · 属土

天梁代表长寿化解和庇护。命宫有天梁的人像一棵大树，能为自己也为人遮风挡雨。

性格：成熟稳重有超越年龄的智慧。从小就显得比同龄人懂事。为人正直有长者风范。喜欢帮助别人看到弱小就生出怜悯之心。

特殊能力：逢凶化吉。别人遇到困难束手无策，天梁人总能找到办法化解。

事业：教育、医疗、社会福利、宗教等为人服务的职业。天梁化禄福气加身；化权成众人依赖；化科名声极好。

感情：天梁人对感情很认真不玩弄感情。男命是成熟伴侣给安全感。女命端庄大方但有时让人有距离感。

特别提醒：最怕化忌。天梁化忌容易被人辜负好心没好报。帮人也要有个度。
''',

    "七杀": '''
【七杀星】杀星 · 将星 · 属金火

七杀是十四主星中"杀气"最重的一颗。天生"大将"气质——果断勇敢有魄力。

性格：刚强果断有开创精神。要么不做做就做到底。天生的将领适合带团队打硬仗。但脾气硬说话硬有时容易得罪人。

事业：管理、军警、体育、工程、创业等需要果断决策力的行业。做普通文员会憋屈——需要挑战需要"打仗"。

感情：男命七杀对太太有责任心但表达方式比较硬。女命七杀能力极强但婚姻要多注意不要太强势。
''',

    "破军": '''
【破军星】杀星 · 夫妻主 · 子女主 · 属水

破军是"破旧立新"的星。一生都在变——不是被逼的变是他们主动追求变化。

性格：喜欢变化不守常规有创造力。最受不了"一成不变"——同样事情做久了就烦。需要新鲜感需要挑战需要"打破再重建"的成就感。

有破坏性也有开创性——拆旧房子是为了盖新房子。适合做开荒牛、创业、创新。

事业：创业、创新、科技、艺术等需要"破旧立新"的行业。不适合传统的、一成不变的岗位。

感情：破军是"夫妻主"但要小心理解——在感情上会有比较大波折。男命破军感情上比较"多"；女命破军劳碌命感情路不太平坦。
''',
}


# ========================================
# 辅星详解
# ========================================
MINOR_STAR_DETAIL = {
    "左辅": "【左辅】贵人星。紫微的左丞相，代表贵人助力。为人宽厚乐于助人，所以别人也愿意帮他。",
    "右弼": "【右弼】贵人星。紫微的右丞相，同样是贵人星。偏暗中的贵人。",
    "文昌": "【文昌】科甲文星。代表学业考试文书。聪明好学善于文字表达。考试运好。",
    "文曲": "【文曲】才艺文星。代表艺术才艺口才。有艺术天赋能说会道。也有桃花的意味。",
    "天魁": "【天魁】阳贵人。明面上的贵人——公开助你的人。利于科甲功名。",
    "天钺": "【天钺】阴贵人。暗中的贵人——关键时刻总有贵人出现。",
    "禄存": "【禄存】财禄之星。入哪个宫哪个宫就有财气。稳重节俭善于存钱。被擎羊陀罗夹着——有钱就有是非。",
    "天马": "【天马】奔波之星。代表走动变化奔波。喜与禄存同宫叫禄马交驰——发财要动。",
    "擎羊": "【擎羊】煞星。代表是非刑克刚毅。性格刚硬但也多波折。",
    "陀罗": "【陀罗】煞星。代表拖延纠缠麻烦。做事容易拖事情往往一波三折。",
    "火星": "【火星】煞星。代表突发急躁爆发。性急但有时能成大事。火星+贪狼=火贪格可横发。",
    "铃星": "【铃星】煞星。代表阴火算计暗中。铃星+贪狼=铃贪格可横发。",
    "地空": "【地空】空亡之星。一生多空想钱财难聚。但有打破常规的意思——创造型人才。",
    "地劫": "【地劫】劫夺之星。一生多破耗钱财难聚。比地空更凶。"
}

# ========================================
# 格局
# ========================================
PATTERNS = {
    "火贪格": {"level": "吉", "content": "火星贪狼同宫形成火贪格！紫微斗数中最有名的暴发户格局。容易在短时间内获得大量财富——但来得快去得也快切记守财。"},
    "铃贪格": {"level": "吉", "content": "铃星贪狼同宫形成铃贪格！同样有暴发潜力但比火贪更稳定——火是爆炸铃是慢热。"},
    "禄马交驰格": {"level": "吉", "content": "禄存天马同宫！发财要靠跑的格局。不适合安坐家中等运到要动起来——出差跑业务越跑财越旺。"},
    "紫府同宫格": {"level": "吉", "content": "紫微天府同宫帝星遇上财库！富贵双全既有领袖气质又有理财天赋。"},
}

def get_major_star_detail(star_name, brightness=None, mutagen=None):
    """获取主星详解"""
    detail = STAR_DETAIL.get(star_name, "")
    if not detail:
        return "该星的详细解读暂未收录。"
    result = detail.strip()
    if brightness:
        if brightness in ("庙", "旺"):
            result += "\n\n命盘中" + star_name + "处于「" + brightness + "」位，是这颗星最旺盛的状态。上述优点会被放大，是极好的配置。"
        elif brightness == "陷":
            result += "\n\n注意：命盘中" + star_name + "处于「陷」位，力量减弱。优点不易发挥缺点反而容易显现。不必担心——了解特点多加谨慎仍然可以趋吉避凶。"
        else:
            result += "\n\n命盘中" + star_name + "处于「" + brightness + "」位，力量中等。"
    if mutagen:
        hua_tips = {
            "禄": "\n\n此外" + star_name + "化禄——这是极好的。上天给这颗星加了财富buff，财禄通达做事的回报率比一般人高。",
            "权": "\n\n此外" + star_name + "化权——权势加持。做事更有魄力和决断力适合当领导。",
            "科": "\n\n此外" + star_name + "化科——名声加持。容易获得好名声好评价利于考试学术社会地位。",
            "忌": "\n\n此外需要注意——" + star_name + "化忌。化忌代表负面特质被放大。需要在这个领域格外小心——做了坏事的后果比一般人严重。但也别怕化忌也是修行——知道弱项反而可以重点提升。"
        }
        result += hua_tips.get(mutagen, "")
    return result

def get_palace_interpretation(chart_data, palace_name):
    """获取单个宫位的详细解读"""
    palaces = chart_data.get("palaces", [])
    p = None
    for pp in palaces:
        if pp.get("name") == palace_name:
            p = pp
            break
    if not p:
        return "未找到该宫位的数据。"
    lines = ["【" + palace_name + "】" + p.get("branch", "") + "宫 · 天干" + p.get("stem", "")]
    major = p.get("major_stars", [])
    if major:
        lines.append("")
        lines.append("主星：")
        for s in major:
            star_name = s["name"]
            line = "  · " + star_name + "（" + s.get("brightness", "") + "）"
            if s.get("mutagen"):
                line += " [化" + s["mutagen"] + "]"
            lines.append(line)
            detail = STAR_DETAIL.get(star_name, "")
            if detail:
                lines.append("    " + detail.strip()[:200] + "...")
    else:
        lines.append("")
        lines.append("主星：此宫无主星（空宫）。需借对宫星曜来看。")
    minor = p.get("minor_stars", [])
    if minor:
        lines.append("")
        lines.append("辅星：" + "、".join([s["name"] for s in minor]))
        for s in minor:
            detail = MINOR_STAR_DETAIL.get(s["name"], "")
            if detail:
                lines.append("  " + detail)
    adj = p.get("adjective_stars", [])
    if adj:
        key_adj = [a["name"] for a in adj[:6]]
        lines.append("")
        lines.append("杂曜：" + "、".join(key_adj))
    cs = p.get("changsheng12", [])
    if cs:
        lines.append("")
        lines.append("长生状态：" + " ".join(cs[:3]))
    return "\n".join(lines)

def get_full_interpretation(chart_data):
    """生成完整解读"""
    if not chart_data.get("success"):
        return {"error": chart_data.get("error", "排盘失败")}
    result = {
        "title": chart_data.get("zodiac", "") + "年" + chart_data.get("five_elements", "") + "命盘解读",
        "soul_star": chart_data.get("soul", ""),
        "body_star": chart_data.get("body", ""),
        "palace_interps": [],
        "patterns": [],
        "four_hua": [],
        "all_palace_details": {}
    }
    palaces = chart_data.get("palaces", [])
    # 命宫详解
    for p in palaces:
        if p.get("name") == "命宫":
            stars = p.get("major_stars", [])
            detail = ""
            if stars:
                star_names = "、".join([s["name"] for s in stars])
                detail = "命宫在" + p.get("branch", "") + "宫，天干" + p.get("stem", "") + "。\n\n"
                detail += "主星：" + star_names + "\n\n"
                detail += "━━━━━━━━━━━━━━━\n\n"
                for s in stars:
                    detail += get_major_star_detail(s["name"], s.get("brightness"), s.get("mutagen"))
                    detail += "\n\n"
            else:
                detail = "命宫在" + p.get("branch", "") + "宫，无主星（空宫）。\n\n"
                detail += "命宫无主星代表您不是一个单一特质的人——性格比较多元灵活。没有固定主星的模板反而可以根据环境调整自己。\n\n"
                detail += "空宫解读的关键在于借对宫——看迁移宫有什么星其特质会映射到命宫来。"
            result["palace_interps"].append({
                "palace": "命宫",
                "title": "命宫·" + p.get("branch", "") + "宫",
                "content": detail
            })
            break
    # 12宫简明解读（每宫一条，命宫已有详细版故跳过）
    for p in palaces:
        pname = p.get("name")
        if pname == "命宫":
            continue
        stars = p.get("major_stars", [])
        minor = p.get("minor_stars", [])
        sn = "、".join([s["name"] for s in stars]) if stars else "空宫"
        mn = "、".join([s["name"] for s in minor]) if minor else ""
        short = f"{pname}({p.get('branch','')}): "
        if stars:
            for s in stars:
                db_int = get_interpretation_from_db(s["name"], pname.rstrip('宫'))
                if db_int:
                    short += s["name"] + "坐守。" + db_int[:200]
                    break
            if not short.endswith("。"):
                short += sn + "坐守。"
        else:
            short += "空宫，借对宫之力。"
        result["palace_interps"].append({"palace": pname, "title": pname + "·" + p.get("branch","") + "宫", "content": short})
    # 所有宫位详情 (弹窗用)
    for p in palaces:
        result["all_palace_details"][p.get("name")] = get_palace_interpretation(chart_data, p.get("name"))
    # 格局检测
    for p in palaces:
        major_names = [s["name"] for s in p.get("major_stars", [])]
        minor_names = [s["name"] for s in p.get("minor_stars", [])]
        if "火星" in minor_names and "贪狼" in major_names:
            result["patterns"].append({"name": "火贪格", "content": PATTERNS["火贪格"]["content"], "level": "吉"})
        if "铃星" in minor_names and "贪狼" in major_names:
            result["patterns"].append({"name": "铃贪格", "content": PATTERNS["铃贪格"]["content"], "level": "吉"})
        if "禄存" in minor_names and "天马" in minor_names:
            result["patterns"].append({"name": "禄马交驰格", "content": PATTERNS["禄马交驰格"]["content"], "level": "吉"})
        if "紫微" in major_names and "天府" in major_names:
            result["patterns"].append({"name": "紫府同宫格", "content": PATTERNS["紫府同宫格"]["content"], "level": "吉"})
    # 四化解读
    from app.core.config import FOUR_HUA
    chinese_date = chart_data.get("chinese_date", "")
    if chinese_date and len(chinese_date) >= 1:
        year_stem = chinese_date[0]
        if year_stem in FOUR_HUA:
            hua = FOUR_HUA[year_stem]
            hua_meanings = {
                "禄": hua["禄"] + "化禄：这是你命盘中最大的福星。代表财富机遇顺利。" + hua["禄"] + "掌管的宫位是你最容易舒服的领域——在此领域做事事半功倍。",
                "权": hua["权"] + "化权：这是你命盘中最大的权星。代表掌控力决策力权威。" + hua["权"] + "掌管的宫位是你最需要说了算的领域。",
                "科": hua["科"] + "化科：这是你命盘中最大的名星。代表名声学业社会地位。" + hua["科"] + "掌管的宫位是你最容易出名的领域。",
                "忌": hua["忌"] + "化忌：这是你命盘中最需要注意的业力星。代表困难挑战需要修行的地方。" + hua["忌"] + "掌管的宫位是你一生最需要下功夫的领域——刚开始不顺但克服了就是最大的财富。"
            }
            for key in ["禄", "权", "科", "忌"]:
                result["four_hua"].append({"type": "化" + key, "star": hua[key], "meaning": hua_meanings[key]})
    return result


# ========================================
# 数据库查询接口（从 SQLite 读取）
# ========================================
def get_star_from_db(star_name):
    """从数据库获取星曜信息"""
    from app.core.database import SessionLocal
    from app.models.models import Star
    db = SessionLocal()
    try:
        star = db.query(Star).filter(Star.name == star_name).first()
        if star:
            return {
                "name": star.name,
                "star_type": star.star_type,
                "five_element": star.five_element,
                "category": star.category,
                "detail": star.detail
            }
    finally:
        db.close()
    return None

def get_interpretation_from_db(star_name, palace_name):
    """从数据库获取解读"""
    from app.core.database import SessionLocal
    from app.models.models import Interpretation
    db = SessionLocal()
    try:
        interp = db.query(Interpretation).filter(
            Interpretation.star_name == star_name,
            Interpretation.palace_name == palace_name
        ).first()
        if interp:
            return interp.content
        # 模糊匹配：查找同星入同宫的解读
        interp = db.query(Interpretation).filter(
            Interpretation.star_name.like(f"%{star_name}%"),
            Interpretation.palace_name == palace_name
        ).first()
        if interp:
            return interp.content
    finally:
        db.close()
    return None

def get_all_patterns_from_db():
    """从数据库获取所有格局"""
    from app.core.database import SessionLocal
    from app.models.models import Pattern
    db = SessionLocal()
    try:
        patterns = db.query(Pattern).all()
        return [{"name": p.name, "level": p.level, "content": p.content} for p in patterns]
    finally:
        db.close()

def get_patterns_from_db():
    """同 get_all_patterns_from_db，兼容旧名"""
    return get_all_patterns_from_db()

def get_matching_patterns(chart_data):
    """根据命盘数据匹配格局"""
    from app.core.database import SessionLocal
    from app.models.models import Pattern
    db = SessionLocal()
    try:
        patterns = db.query(Pattern).all()
        matched = []
        palaces = chart_data.get("palaces", [])
        
        # 简单匹配规则
        for p in palaces:
            major_names = [s["name"] for s in p.get("major_stars", [])]
            minor_names = [s["name"] for s in p.get("minor_stars", [])]
            all_names = major_names + minor_names
            
            for pt in patterns:
                name = pt.name
                if name == "火贪格" and "火星" in minor_names and "贪狼" in major_names:
                    matched.append({"name": name, "level": pt.level, "content": pt.content})
                elif name == "铃贪格" and "铃星" in minor_names and "贪狼" in major_names:
                    matched.append({"name": name, "level": pt.level, "content": pt.content})
                elif name == "禄马交驰" and "禄存" in minor_names and "天马" in minor_names:
                    matched.append({"name": name, "level": pt.level, "content": pt.content})
                elif name == "紫府同宫" and "紫微" in major_names and "天府" in major_names:
                    matched.append({"name": name, "level": pt.level, "content": pt.content})
                elif name == "武贪格" and "武曲" in major_names and "贪狼" in major_names:
                    matched.append({"name": name, "level": pt.level, "content": pt.content})
                elif name == "杀破狼":
                    if any(s in major_names for s in ["七杀","破军","贪狼"]):
                        matched.append({"name": name, "level": pt.level, "content": pt.content})
                elif name == "机月同梁":
                    if any(s in major_names for s in ["天机","太阴","天同","天梁"]):
                        matched.append({"name": name, "level": pt.level, "content": pt.content})
                elif name == "日月同宫" and "太阳" in major_names and "太阴" in major_names:
                    matched.append({"name": name, "level": pt.level, "content": pt.content})
                elif name == "巨日同宫" and "巨门" in major_names and "太阳" in major_names:
                    matched.append({"name": name, "level": pt.level, "content": pt.content})
        
        db.close()
        return matched
    except Exception as e:
        return []
