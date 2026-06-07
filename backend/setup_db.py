#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""首次运行自动初始化数据库并填充种子数据"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.core.database import init_db, SessionLocal
from app.models.models import Star, Palace, Pattern, Interpretation
import json

init_db()

db = SessionLocal()
existing = db.query(Interpretation).count()

if existing == 0:
    print("首次运行，正在导入数据...")
    
    # 从 seed 目录读取
    seed_dir = os.path.join(os.path.dirname(__file__), "data", "seed")
    
    # 星曜数据
    STARS = [
        {"name":"紫微","star_type":"major","five_element":"土","category":"帝星/官禄主","detail":"紫微帝星，敦厚有主见。喜左辅右弼相佐。"},
        {"name":"天机","star_type":"major","five_element":"木","category":"智慧星/兄弟主","detail":"天机智慧星，聪明善谋。思虑过多易犹豫。"},
        {"name":"太阳","star_type":"major","five_element":"火","category":"中天主星/父星夫星","detail":"太阳光明磊落。喜白天生人，落陷奔波。"},
        {"name":"武曲","star_type":"major","five_element":"金","category":"财星/将星","detail":"武曲财星，刚毅果断善理财。宜金融军警。"},
        {"name":"天同","star_type":"major","five_element":"水","category":"福星/福德主","detail":"天同福星，温和善良有福气。乐于享受。"},
        {"name":"廉贞","star_type":"major","five_element":"火","category":"杀星/官禄主","detail":"廉贞杀星有才华有冲劲。易惹是非。"},
        {"name":"天府","star_type":"major","five_element":"土","category":"财库/南斗主令","detail":"天府财库星，稳重保守善守成。"},
        {"name":"太阴","star_type":"major","five_element":"水","category":"中天主星/母星妻星财星","detail":"太阴温柔细腻。喜夜生人，庙旺主富。"},
        {"name":"贪狼","star_type":"major","five_element":"水木","category":"桃花星/欲望星","detail":"贪狼桃花星，多才多艺善交际。"},
        {"name":"巨门","star_type":"major","five_element":"水","category":"是非星/口舌星","detail":"巨门口舌星，善于言辞但招是非。"},
        {"name":"天相","star_type":"major","five_element":"水","category":"印星/官禄主","detail":"天相印星，正直公正有正义感。"},
        {"name":"天梁","star_type":"major","five_element":"土","category":"荫星/寿星/父母主","detail":"天梁荫星，清高稳重可逢凶化吉。"},
        {"name":"七杀","star_type":"major","five_element":"金火","category":"杀星/将星","detail":"七杀杀星，刚强果断有魄力。"},
        {"name":"破军","star_type":"major","five_element":"水","category":"杀星/夫妻主","detail":"破军杀星，喜欢变化有创造力。"},
        {"name":"左辅","star_type":"minor","five_element":"土","category":"贵人","detail":"贵人星，有助力。"},
        {"name":"右弼","star_type":"minor","five_element":"水","category":"贵人","detail":"贵人星，暗中相助。"},
        {"name":"文昌","star_type":"minor","five_element":"金","category":"科甲","detail":"文星，利学业考试。"},
        {"name":"文曲","star_type":"minor","five_element":"水","category":"才艺","detail":"才艺星，也主桃花。"},
        {"name":"天魁","star_type":"minor","five_element":"火","category":"贵人","detail":"阳贵人，公开相助。"},
        {"name":"天钺","star_type":"minor","five_element":"火","category":"贵人","detail":"阴贵人，暗中相助。"},
        {"name":"禄存","star_type":"minor","five_element":"土","category":"财禄","detail":"财禄星，入宫有财气。"},
        {"name":"天马","star_type":"minor","five_element":"火","category":"变动","detail":"变动星，一生奔波。"},
        {"name":"擎羊","star_type":"minor","five_element":"金","category":"煞星","detail":"煞星，刑克是非。"},
        {"name":"陀罗","star_type":"minor","five_element":"金","category":"煞星","detail":"煞星，拖延纠缠。"},
        {"name":"火星","star_type":"minor","five_element":"火","category":"煞星","detail":"煞星，突发急躁。+贪狼=火贪格。"},
        {"name":"铃星","star_type":"minor","five_element":"火","category":"煞星","detail":"煞星，阴火算计。+贪狼=铃贪格。"},
        {"name":"地空","star_type":"minor","five_element":"火","category":"煞星","detail":"空亡星，多空想钱财难聚。"},
        {"name":"地劫","star_type":"minor","five_element":"火","category":"煞星","detail":"劫夺星，多破耗。"},
    ]
    
    PALACES = [
        {"name":"命宫","sequence":0,"life_domain":"先天命格/性格/运势根基","base_desc":"代表先天性格与命运走向。"},
        {"name":"兄弟","sequence":1,"life_domain":"兄弟姐妹/同辈关系","base_desc":"兄弟姐妹缘分与同辈朋友。"},
        {"name":"夫妻","sequence":2,"life_domain":"婚姻/配偶/感情","base_desc":"婚姻状况与配偶特质。"},
        {"name":"子女","sequence":3,"life_domain":"子女/晚辈/生育","base_desc":"子女缘分与生育能力。"},
        {"name":"财帛","sequence":4,"life_domain":"财富/收入/理财","base_desc":"财运与收入来源。"},
        {"name":"疾厄","sequence":5,"life_domain":"健康/疾病/体质","base_desc":"身体健康与疾病倾向。"},
        {"name":"迁移","sequence":6,"life_domain":"外出/旅行/变动","base_desc":"外出运与社会形象。"},
        {"name":"仆役","sequence":7,"life_domain":"朋友/下属/交际","base_desc":"朋友关系与下属缘分。"},
        {"name":"官禄","sequence":8,"life_domain":"事业/工作/成就","base_desc":"事业发展与社会地位。"},
        {"name":"田宅","sequence":9,"life_domain":"房产/家庭/祖业","base_desc":"房产运与家庭环境。"},
        {"name":"福德","sequence":10,"life_domain":"福气/精神/享受","base_desc":"福气精神与晚年运势。"},
        {"name":"父母","sequence":11,"life_domain":"父母/长辈/上司","base_desc":"父母缘分与长辈关系。"},
    ]
    
    PATTERNS = [
        {"name":"火贪格","level":"excellent","content":"火星贪狼同宫。最著名的暴发户格局。"},
        {"name":"铃贪格","level":"excellent","content":"铃星贪狼同宫。横发格比火贪稳定。"},
        {"name":"禄马交驰","level":"excellent","content":"禄存天马同宫。发财靠跑越动财越旺。"},
        {"name":"紫府同宫","level":"excellent","content":"紫微天府同宫。帝星遇财库富贵双全。"},
        {"name":"府相朝垣","level":"excellent","content":"天府天相会照。稳重有福宜公职。"},
        {"name":"阳梁昌禄","level":"excellent","content":"太阳天梁文昌禄存会照。科举功名。"},
        {"name":"机月同梁","level":"good","content":"天机太阴天同天梁。公务员格。"},
        {"name":"辅弼夹命","level":"excellent","content":"左辅右弼夹命宫。贵人不断。"},
        {"name":"昌曲夹命","level":"excellent","content":"文昌文曲夹命。文采斐然。"},
        {"name":"双禄朝垣","level":"excellent","content":"化禄禄存同会三方。财源涌动。"},
        {"name":"三奇加会","level":"excellent","content":"禄权科齐会三方。大贵之格。"},
        {"name":"石中隐玉","level":"excellent","content":"巨门在子午。美玉藏石时来运转。"},
        {"name":"明珠出海","level":"excellent","content":"太阳卯太阴亥对照。光芒万丈。"},
        {"name":"武贪格","level":"good","content":"武曲贪狼同宫。有财有艺需谨慎。"},
        {"name":"杀破狼","level":"neutral","content":"七杀破军贪狼。一生变动大。"},
        {"name":"日月同宫","level":"good","content":"太阳太阴同宫。阴阳调和。"},
        {"name":"日月夹命","level":"excellent","content":"太阳太阴夹命。贵人不断。"},
        {"name":"巨日同宫","level":"good","content":"巨门太阳同宫。口才出众。"},
        {"name":"魁钺夹命","level":"good","content":"天魁天钺夹命。贵人相助。"},
        {"name":"科权双会","level":"good","content":"化科化权同会。名权双美。"},
        {"name":"辅弼同会","level":"good","content":"左辅右弼同会三方。贵人不绝。"},
        {"name":"魁钺同会","level":"good","content":"天魁天钺同会。机遇不断。"},
        {"name":"化禄入财","level":"good","content":"化禄在财帛宫。财运亨通。"},
        {"name":"化权入官","level":"good","content":"化权在官禄宫。事业掌控力。"},
        {"name":"羊陀夹忌","level":"caution","content":"化忌坐命擎羊陀罗夹。压抑。"},
        {"name":"火铃夹命","level":"caution","content":"火星铃星夹命。性急易冲动。"},
        {"name":"空劫夹命","level":"caution","content":"地空地劫夹命。财来财去。"},
        {"name":"廉杀羊","level":"caution","content":"廉贞七杀擎羊。血光官非。"},
        {"name":"巨火羊","level":"caution","content":"巨门火星擎羊。官非口舌。"},
        {"name":"铃昌陀武","level":"caution","content":"铃星文昌陀罗武曲。事业挫折。"},
        {"name":"马头带箭","level":"caution","content":"天马擎羊同宫。奔波劳碌。"},
    ]
    
    for s in STARS: db.add(Star(**s))
    for p in PALACES: db.add(Palace(**p))
    for pt in PATTERNS: db.add(Pattern(name=pt["name"], level=pt["level"], content=pt["content"]))
    
    # 加载解读数据
    interp_files = ["star_palace_part1.json", "star_palace_part2.json", "star_palace_part3.json"]
    for fname in interp_files:
        fpath = os.path.join(seed_dir, fname)
        if os.path.exists(fpath):
            with open(fpath, "r", encoding="utf-8") as f:
                data = json.load(f)
            for star_name, palaces in data.items():
                for palace_name, content in palaces.items():
                    db.add(Interpretation(star_name=star_name, palace_name=palace_name, content=content, source="紫微斗数大全/光明/天纪"))
    
    # 夫妻宫解读（从 heming-knowledge）
    spouse_file = os.path.join(seed_dir, "star_spouse.json")
    if os.path.exists(spouse_file):
        with open(spouse_file, "r", encoding="utf-8") as f:
            spouse_data = json.load(f)
        for star_name, data in spouse_data.items():
            content = f"【{star_name}入夫妻宫】\n核心：{data.get('summary','')}\n吉象：{data.get('good','')}\n凶象：{data.get('bad','')}\n配偶特质：{data.get('spouse_traits','')}\n婚期建议：{data.get('timing','')}\n倪师箴言：{data.get('ni_quote','')}"
            db.add(Interpretation(star_name=star_name, palace_name="夫妻", content=content, source="倪海厦《天纪》"))
    
    db.commit()
    cnt = db.query(Interpretation).count()
    print(f"✅ 导入完成：{db.query(Star).count()} 星曜 / {db.query(Palace).count()} 宫位 / {db.query(Pattern).count()} 格局 / {cnt} 解读")
else:
    print(f"✅ 数据库已就绪：{db.query(Star).count()} 星曜 / {db.query(Palace).count()} 宫位 / {db.query(Pattern).count()} 格局 / {existing} 解读")

db.close()
