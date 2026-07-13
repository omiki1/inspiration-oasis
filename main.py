import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
from common import get_llm_response
import os
import base64

# ── 页面配置 ─────────────────────────────────────────────
st.set_page_config(
    page_title="灵感绿洲 · Inspiration Oasis",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_dotenv()

# ── 图片路径 ─────────────────────────────────────────────
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
BG_PATH = os.path.join(PROJECT_DIR, "img", "bizhi.jpg")
LOADING_GIF_PATH = os.path.join(PROJECT_DIR, "img", "1757987883981.gif")


def img_to_base64(path):
    if not os.path.exists(path):
        return ""
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()


BG_BASE64 = img_to_base64(BG_PATH)
LOADING_BASE64 = img_to_base64(LOADING_GIF_PATH)
BG_STYLE = (f'background: url("data:image/jpeg;base64,{BG_BASE64}") no-repeat center center fixed;'
            if BG_BASE64 else "background: linear-gradient(135deg, #10251a, #163f2a);")

# ── CSS ─────────────────────────────────────────────────
st.markdown(f"""
<style>
    /* === 页面背景：bizhi.jpg 满铺 === */
    .stApp {{
        {BG_STYLE}
        background-size: cover;
    }}

    /* === 整页暗色遮罩：覆盖全部壁纸 === */
    .stApp::before {{
        content: "";
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: rgba(0, 0, 0, 0.55);
        z-index: 0;
        pointer-events: none;
    }}

    /* === 主内容区 === */
    .main .block-container {{
        background: transparent;
        border-radius: 20px;
        padding: 2rem 2.5rem;
        margin-top: 1rem;
    }}

    /* === 侧边栏：纯白底 + 降低壁纸明度 === */
    section[data-testid="stSidebar"] > div:first-child {{
        background: rgba(255, 255, 255, 0.6);
    }}
    /* 侧边栏文字：深绿 */
    section[data-testid="stSidebar"] * {{
        color: #1a4a2e !important;
    }}
    /* 侧边栏输入框 */
    section[data-testid="stSidebar"] input {{
        background: rgba(255, 255, 255, 0.7) !important;
        border: 1px solid rgba(39, 174, 96, 0.3) !important;
        color: #1a4a2e !important;
    }}
    section[data-testid="stSidebar"] input::placeholder {{
        color: rgba(26, 74, 46, 0.4) !important;
    }}
    /* 侧边栏分割线 */
    section[data-testid="stSidebar"] hr {{
        border-color: rgba(39, 174, 96, 0.2) !important;
    }}

    /* === 通用透明卡片 === */
    .glass-card {{
        background: transparent;
        border-radius: 16px;
        padding: 1.5rem;
        margin: 0.5rem 0;
    }}

    /* === 输出气泡：透明 + 白字 === */
    .output-bubble {{
        background: rgba(255, 255, 255, 0.08);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 20px;
        padding: 1.5rem 2rem;
        margin: 1rem 0;
        line-height: 1.9;
        font-size: 1rem;
        color: rgba(255, 255, 255, 0.92);
    }}

    /* === 标题：亮绿白 === */
    .oasis-title {{
        font-size: 2.8rem;
        font-weight: 800;
        background: linear-gradient(135deg, #5dde8e, #a0ecc0);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }}
    .oasis-subtitle {{
        color: rgba(255, 255, 255, 0.7);
        font-size: 1.1rem;
    }}

    /* === 按钮：绿色渐变 === */
    .stButton > button {{
        background: linear-gradient(135deg, #27ae60, #2ecc71) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.6rem 2rem !important;
        font-weight: 600 !important;
        transition: all 0.3s !important;
    }}
    .stButton > button:hover {{
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(39, 174, 96, 0.35) !important;
    }}

    /* === 输入框：暗底白字 === */
    .stTextArea > div > div > textarea {{
        background: rgba(255, 255, 255, 0.08) !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        border-radius: 12px !important;
        color: rgba(255, 255, 255, 0.9) !important;
    }}
    .stTextArea > div > div > textarea::placeholder {{
        color: rgba(255, 255, 255, 0.35) !important;
    }}

    /* === 温度标签 === */
    .temp-label {{
        color: #27ae60;
        font-weight: 600;
        font-size: 0.9rem;
    }}

    /* === 分割线（主内容区） === */
    hr {{
        border-color: rgba(255, 255, 255, 0.15) !important;
    }}

    /* === 加载动画容器 === */
    .loading-container {{
        display: flex;
        justify-content: center;
        align-items: center;
        padding: 2rem;
    }}
    .loading-container img {{
        width: 120px;
        height: 120px;
    }}

    /* === 底部 CTA === */
    .footer-cta {{
        text-align: center;
        margin-top: 3rem;
        color: rgba(255, 255, 255, 0.5);
    }}
</style>
""", unsafe_allow_html=True)

# ── 模式定义 ─────────────────────────────────────────────
MODES = {
    "灵感发散": {
        "icon": "💡",
        "desc": "输入一个主题，AI 从多个维度为你发散创意灵感",
        "placeholder": "例如：可持续时尚、未来教育、AI医疗...",
        "system_prompt": """你是一位顶尖的创意总监，擅长从不同角度挖掘灵感。
用户会给你一个主题，请从以下5个维度各给出一个创意灵感：
1. 跨界融合 - 与其他领域结合的奇思妙想
2. 未来趋势 - 3-5年后的前瞻视角
3. 情感共鸣 - 打动人心的情感切入点
4. 颠覆常规 - 打破传统框架的大胆想法
5. 实用落地 - 可立即执行的具体方案

用简洁的卡片式输出，每个灵感控制在80字以内，用「」标注灵感名称，用——分隔描述。
格式：
「灵感名称」—— 创意描述""",
        "default_temp": 0.95,
    },
    "文案魔法": {
        "icon": "✨",
        "desc": "将粗糙的文字打磨成闪耀的珠宝级文案",
        "placeholder": "把你想优化的文字粘贴在这里...",
        "system_prompt": """你是一位获得过戛纳广告奖的资深文案。用户会给你一段文字，请将它优化成3个不同风格的版本：

1. 🌿 清新自然风 - 温暖、真诚、如沐春风
2. 🔥 冲击力风 - 短促有力、直击痛点、让人过目不忘
3. 🌙 文艺诗意风 - 优雅、有韵味、留白之美

每个版本控制在100字以内，用风格名称作为小标题。""",
        "default_temp": 0.85,
    },
    "故事编织": {
        "icon": "🧶",
        "desc": "给你3个关键词，AI编织一个意想不到的微故事",
        "placeholder": "输入3个关键词，用空格或逗号分隔，如：月光 旧钢琴 重逢",
        "system_prompt": """你是一位擅长微小说的作家，善于用极少的文字创造丰富的意象。
用户会给你3个关键词，请围绕它们创作一个微型故事。

要求：
- 200字以内
- 有起承转合
- 结尾要有余味
- 语言精炼而富有画面感

直接讲故事，不需要额外说明。""",
        "default_temp": 0.9,
    },
    "金句工坊": {
        "icon": "💎",
        "desc": "围绕一个主题，生成原创的洞察金句",
        "placeholder": "例如：坚持、孤独、成长、勇气...",
        "system_prompt": """你是一位哲学思考者兼诗人，擅长提炼生活的本质为精炼的句子。
用户会给你一个主题，请生成5条原创金句。

要求：
- 每条20字以内
- 有洞察力，能引发共鸣
- 风格多元：有的温暖、有的犀利、有的诗意
- 每条用 • 开头

直接输出金句，不需要编号和解释。""",
        "default_temp": 0.92,
    },
}

# ── 侧边栏 ──────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🌿 灵感绿洲")
    st.markdown('<p class="oasis-subtitle">Inspiration Oasis · DeepSeek v4</p>',
                unsafe_allow_html=True)
    st.divider()

    api_key = st.text_input(
        "🔑 API Key",
        value=os.getenv("OPENAI_API_KEY", ""),
        type="password",
        placeholder="输入你的 DeepSeek API Key"
    )

    st.divider()

    st.markdown("### 🎯 选择模式")
    mode = st.radio(
        "模式",
        options=list(MODES.keys()),
        format_func=lambda x: f"{MODES[x]['icon']} {x}",
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### 🌡️ 创意温度")
    temperature = st.slider(
        "temperature",
        min_value=0.0,
        max_value=1.5,
        value=MODES[mode]["default_temp"],
        step=0.05,
        help="越高越天马行空，越低越严谨保守",
        label_visibility="collapsed"
    )
    c1, c2, c3 = st.columns(3)
    c1.markdown('<p style="font-size:0.7rem;color:#999;">❄️ 严谨</p>', unsafe_allow_html=True)
    c3.markdown('<p style="font-size:0.7rem;color:#999;text-align:right;">🔥 狂野</p>', unsafe_allow_html=True)

    temp_desc = ("🔥🔥🔥 极度狂野" if temperature > 1.2 else
                 "🔥🔥 创意模式" if temperature > 0.9 else
                 "🔥 适度创意" if temperature > 0.7 else
                 "⚖️ 平衡" if temperature > 0.4 else "❄️ 严谨精确")
    st.markdown(f'<p class="temp-label">当前: {temp_desc} ({temperature:.2f})</p>',
                unsafe_allow_html=True)

    st.divider()
    st.markdown("""
    <div style="font-size:0.8rem; color:#888;">
    <b>灵感绿洲</b> · DeepSeek v4<br>
    让AI激发你的灵感之源
    </div>
    """, unsafe_allow_html=True)

# ── 主区域 ──────────────────────────────────────────────
current_mode = MODES[mode]

st.markdown(f'<p class="oasis-title">{current_mode["icon"]} {mode}</p>',
            unsafe_allow_html=True)
st.markdown(f'<p class="oasis-subtitle">{current_mode["desc"]}</p>',
            unsafe_allow_html=True)
st.divider()

# 输入区
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
col_a, col_b = st.columns([5, 1])
with col_a:
    user_input = st.text_area(
        "输入",
        placeholder=current_mode["placeholder"],
        height=100,
        label_visibility="collapsed"
    )
with col_b:
    st.markdown("<br>", unsafe_allow_html=True)
    submit = st.button("✨ 生成", use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

# ── 核心逻辑 ─────────────────────────────────────────────
if submit and user_input.strip() and api_key:
    client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com")

    # 显示加载 GIF
    loading_placeholder = st.empty()
    with loading_placeholder.container():
        st.markdown(f"""
        <div class="loading-container">
            <img src="data:image/gif;base64,{LOADING_BASE64}"
                 alt="loading"
                 style="width:140px;height:140px;">
        </div>
        <p style="text-align:center;color:rgba(255,255,255,0.6);font-size:1rem;">
            {current_mode['icon']} AI 正在{mode}中...
        </p>
        """, unsafe_allow_html=True)

    try:
        stream = get_llm_response(
            client=client,
            system_prompt=current_mode["system_prompt"],
            user_prompt=user_input.strip(),
            model="deepseek-v4-pro",
            temperature=temperature,
            stream=True
        )

        # 清除加载动画
        loading_placeholder.empty()

        # 输出气泡 + 流式输出（白字）
        full_response = ""
        output_placeholder = st.empty()
        for chunk in stream:
            if chunk.choices and len(chunk.choices) > 0:
                content = chunk.choices[0].delta.content
                if content:
                    full_response += content
                    output_placeholder.markdown(
                        f'<div class="output-bubble">{full_response.replace(chr(10), "<br>")}</div>',
                        unsafe_allow_html=True
                    )

    except Exception as e:
        loading_placeholder.empty()
        st.error(f"调用失败: {str(e)}")

elif submit and not api_key:
    st.warning("⚠️ 请在侧边栏输入你的 API Key")
elif submit and not user_input.strip():
    st.warning("⚠️ 请输入内容后再生成")

# ── 底部 ─────────────────────────────────────────────────
if not submit:
    st.markdown("""
    <div class="footer-cta">
        <p style="font-size:2rem;">🌿</p>
        <p>选择一个模式，输入你的想法，让灵感自然生长</p>
    </div>
    """, unsafe_allow_html=True)
