# -*- coding: utf-8 -*-
"""KAIST 최명재 교수 · 다크 팩토리 & 피지컬 AI 10강 — 강의 대본 로더.

각 강의 대본은 src/scripts/lec{01..10}.py 의 LECTURE 딕셔너리.
각 슬라이드: id, nav(슬라이드 목록 제목), narration(자막 표시용 원문).
`to_say` 는 pronunciation map(PRON)을 거쳐 TTS 입력으로 변환된다.
"""

# TTS 가 자연스럽게 읽도록 영문/약어를 한글 발음으로 치환 (긴 것부터 먼저)
PRON = [
    ("Physical Intelligence", "피지컬 인텔리전스"),
    ("NVIDIA Omniverse", "엔비디아 옴니버스"),
    ("Omniverse", "옴니버스"),
    ("Isaac Sim", "아이작 심"),
    ("Isaac Lab", "아이작 랩"),
    ("Sim-to-Real", "심 투 리얼"),
    ("Sim2Real", "심 투 리얼"),
    ("Open X-Embodiment", "오픈 엑스 엠바디먼트"),
    ("Digital Twin", "디지털 트윈"),
    ("Physical AI", "피지컬 에이아이"),
    ("Robot-as-a-Service", "로봇 애즈 어 서비스"),
    ("Lights-out", "라이트아웃"),
    ("Giga Press", "기가 프레스"),
    ("Gigafactory", "기가팩토리"),
    ("HMGICS", "에이치엠지아이씨에스"),
    ("Hyper IMP", "하이퍼 아이엠피"),
    ("KAIST", "카이스트"),
    ("Fanuc", "파낙"),
    ("FANUC", "파낙"),
    ("Xiaomi", "샤오미"),
    ("Tesla", "테슬라"),
    ("Siemens", "지멘스"),
    ("Amberg", "암베르크"),
    ("Boston Dynamics", "보스턴 다이내믹스"),
    ("Unitree", "유니트리"),
    ("UBTech", "유비텍"),
    ("UBTECH", "유비텍"),
    ("Walker S1", "워커 에스 원"),
    ("Walker S", "워커 에스"),
    ("Figure 02", "피규어 제로투"),
    ("Figure 03", "피규어 제로쓰리"),
    ("Figure", "피규어"),
    ("Optimus", "옵티머스"),
    ("Atlas", "아틀라스"),
    ("Digit", "디짓"),
    ("Agility", "어질리티"),
    ("GXO", "지엑스오"),
    ("Amazon", "아마존"),
    ("DeepFleet", "딥플릿"),
    ("OpenVLA", "오픈 브이엘에이"),
    ("GR00T", "지루트"),
    ("Gemini Robotics", "제미나이 로보틱스"),
    ("Helix", "힐릭스"),
    ("RT-2", "알티 투"),
    ("RT-X", "알티 엑스"),
    ("Octo", "옥토"),
    ("ACT", "에이씨티"),
    ("Diffusion Policy", "디퓨전 폴리시"),
    ("MuJoCo", "무조코"),
    ("Gazebo", "가제보"),
    ("Newton", "뉴턴"),
    ("PatchCore", "패치코어"),
    ("MVTec", "엠브이텍"),
    ("C-MAPSS", "씨 맵스"),
    ("SLAM", "슬램"),
    ("LiDAR", "라이다"),
    ("VLA", "브이엘에이"),
    ("VLM", "브이엘엠"),
    ("LLM", "엘엘엠"),
    ("SCADA", "스카다"),
    ("OPC UA", "오피시 유에이"),
    ("OPC-UA", "오피시 유에이"),
    ("MQTT", "엠큐티티"),
    ("Sparkplug", "스파크플러그"),
    ("Profinet", "프로피넷"),
    ("EtherCAT", "이더캣"),
    ("Modbus", "모드버스"),
    ("PLC", "피엘씨"),
    ("MES", "엠이에스"),
    ("ERP", "이알피"),
    ("ISA-95", "아이에스에이 구십오"),
    ("IEC 62443", "아이이씨 육이사사삼"),
    ("IEC", "아이이씨"),
    ("ISO 10218", "아이에스오 만이백일십팔"),
    ("ISO 3691-4", "아이에스오 삼육구일 사"),
    ("ISO/TS 15066", "아이에스오 티에스 만오천육십육"),
    ("ISO 10816", "아이에스오 만팔십육"),
    ("ISO", "아이에스오"),
    ("AMR", "에이엠알"),
    ("AGV", "에이지브이"),
    ("cobot", "코봇"),
    ("협동로봇", "협동로봇"),
    ("CAPEX", "캐펙스"),
    ("OPEX", "오펙스"),
    ("OEE", "오이이"),
    ("ROI", "알오아이"),
    ("BEP", "비이피"),
    ("RaaS", "로봇 애즈 어 서비스"),
    ("NPV", "엔피브이"),
    ("IRR", "아이알알"),
    ("TCO", "티시오"),
    ("COPQ", "코팍"),
    ("VDA 5050", "브이디에이 오공오공"),
    ("ROS 2", "로스 투"),
    ("GPU", "지피유"),
    ("NPU", "엔피유"),
    ("CPU", "씨피유"),
    ("TSN", "티에스엔"),
    ("PTP", "피티피"),
    ("5G", "파이브지"),
    ("6D", "식스디"),
    ("3D", "쓰리디"),
    ("2D", "투디"),
    ("UX", "유엑스"),
    ("VC", "브이씨"),
    ("LP", "엘피"),
    ("PoC", "피오씨"),
    ("SI", "에스아이"),
    ("SW", "에스더블유"),
    ("HW", "에이치더블유"),
    ("DX", "디엑스"),
    ("AX", "에이엑스"),
    ("OT", "오티"),
    ("IT", "아이티"),
    ("USD", "유에스디"),
    ("PDF", "피디에프"),
    ("CNC", "씨엔씨"),
    ("AI", "에이아이"),
]


def to_say(text: str) -> str:
    out = text
    for a, b in PRON:
        out = out.replace(a, b)
    return out


def S(sid, nav, narration):
    return {"id": sid, "nav": nav, "narration": narration.strip()}


def _load():
    import importlib
    lectures = []
    for i in range(1, 11):
        try:
            mod = importlib.import_module(f"scripts.lec{i:02d}")
        except ModuleNotFoundError:
            continue
        lectures.append(mod.LECTURE)
    return lectures


LECTURES = _load()


if __name__ == "__main__":
    for lec in LECTURES:
        total = 0
        print(f"\n== {lec['tag']} {lec['title']}")
        for s in lec["slides"]:
            n = len(s["narration"])
            total += n
            print(f"  {s['id']}  {n:4d} chars  ~{n/7.15:5.1f}s  {s['nav']}")
        print(f"  TOTAL {total} chars ~ {total/7.15/60:.1f} min")
