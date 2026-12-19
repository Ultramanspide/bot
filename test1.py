import os
from openai import OpenAI
import streamlit as st

st.set_page_config(
    page_title="6 Sigma Semiconductor Support", page_icon="⚡", layout="centered"
)

# Custom CSS for dark modern theme & rounded chat bubbles
st.markdown(
    """
    <style>
        .stApp {
            background-color: #12151a;
            color: #f1f5f9;
        }

        [data-testid="stSidebar"] {
            background-color: #171b22;
        }

        [data-testid="stChatMessage"] {
            border-radius: 14px;
            padding: 10px 14px;
            margin-bottom: 10px;
            max-width: 85%;
        }

        [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
            background-color: #262a33;
            border: 1px solid #343946;
            margin-right: auto;
        }

        [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
            background-color: #0097b2;
            color: #ffffff;
            margin-left: auto;
            flex-direction: row-reverse;
            text-align: left;
        }

        [data-testid="stChatInput"] textarea {
            background-color: #1e222b !important;
            color: #f1f5f9 !important;
            border: 1px solid #333946 !important;
            border-radius: 12px !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

if "selected_language" not in st.session_state:
    st.session_state.selected_language = "English"

if "messages" not in st.session_state:
    st.session_state.messages = []

translations = {
    "English": {
        "title": "⚡ 6 Sigma Semiconductor Assistant",
        "desc": (
            "Welcome to the official assistant for [6 Sigma"
            " Semiconductor](https://www.6sigmasemi.com). Ask me anything about"
            " our products, datasheets, or general questions!"
        ),
        "controls": "⚙️ Controls",
        "lang_label": "🌐 Language Selector",
        "contact_btn": "✉️ Contact 6 Sigma Semiconductor",
        "clear": "🗑️ Clear Chat History",
        "current_lang": "Current Language",
        "quick_title": "💡 **Quick Questions:**",
        "q1_label": "XC2000 Specs",
        "q1_prompt": (
            "What are the voltage specifications and electrical parameters for"
            " the XC2000?"
        ),
        "q2_label": "SX6000 Overview",
        "q2_prompt": (
            "Can you provide the specifications for the SX6000 device?"
        ),
        "q3_label": "Contact Support",
        "q3_prompt": (
            "How can I contact 6 Sigma Semiconductor technical support?"
        ),
        "chat_input": "Ask Chatbot",
        "spinner": "Thinking...",
        "source": "📌 **Source Reference:**",
    },
    "Hong Kongnese": {
        "title": "⚡ 6 Sigma 半導體助手",
        "desc": (
            "歡迎使用 [6 Sigma"
            " 半導體](https://www.6sigmasemi.com) 官方助手。隨時向我查詢有關產品、數據表或任何一般問題！"
        ),
        "controls": "⚙️ 控制面板",
        "lang_label": "🌐 語言選擇",
        "contact_btn": "✉️ 聯絡 6 Sigma 半導體",
        "clear": "🗑️ 清除聊天記錄",
        "current_lang": "當前語言",
        "quick_title": "💡 **快速問題：**",
        "q1_label": "XC2000 規格",
        "q1_prompt": "請問 XC2000 的電壓規格和電氣參數是什麼？",
        "q2_label": "SX6000 概述",
        "q2_prompt": "可以提供 SX6000 裝置的規格嗎？",
        "q3_label": "聯絡支援",
        "q3_prompt": "我該如何聯絡 6 Sigma 半導體技術支援團隊？",
        "chat_input": "向聊天機器人提問",
        "spinner": "思考中...",
        "source": "📌 **來源參考：**",
    },
    "Chinese": {
        "title": "⚡ 6 Sigma 半导体助手",
        "desc": (
            "欢迎使用 [6 Sigma"
            " 半导体](https://www.6sigmasemi.com) 官方助手。随时向我查询有关产品、数据表或任何一般问题！"
        ),
        "controls": "⚙️ 控制面板",
        "lang_label": "🌐 语言选择",
        "contact_btn": "✉️ 联系 6 Sigma 半导体",
        "clear": "🗑️ 清除聊天记录",
        "current_lang": "当前语言",
        "quick_title": "💡 **快速问题：**",
        "q1_label": "XC2000 规格",
        "q1_prompt": "请问 XC2000 的电压规格和电气参数是什么？",
        "q2_label": "SX6000 概述",
        "q2_prompt": "可以提供 SX6000 装置的规格吗？",
        "q3_label": "联系支持",
        "q3_prompt": "我该如何联系 6 Sigma 半导体技术支持团队？",
        "chat_input": "向聊天机器人提问",
        "spinner": "思考中...",
        "source": "📌 **来源参考：**",
    },
}

current_lang = st.session_state.selected_language
t = translations.get(current_lang, translations["English"])

with st.sidebar:
    st.header(t["controls"])

    languages = [
        "Hong Kongnese",
        "English",
        "Chinese",
        "---",
        "Arabic",
        "Bengali",
        "French",
        "German",
        "Hindi",
        "Italian",
        "Japanese",
        "Korean",
        "Portuguese",
        "Russian",
        "Spanish",
    ]

    chosen_lang = st.selectbox(
        t["lang_label"],
        options=languages,
        index=(
            languages.index(current_lang)
            if current_lang in languages
            else 1
        ),
    )

    if chosen_lang != "---" and chosen_lang != current_lang:
        st.session_state.selected_language = chosen_lang
        st.rerun()

    st.caption(f"{t['current_lang']}: **{current_lang}**")
    st.markdown("---")

    st.link_button(
        t["contact_btn"],
        url="https://www.6sigmasemi.com/contact",
        use_container_width=True,
        type="primary",
    )

    if st.button(t["clear"], use_container_width=True):
        st.session_state.messages = []
        st.rerun()

st.title(t["title"])
st.markdown(t["desc"])

if "ARK_API_KEY" not in st.secrets:
    st.error(
        "ARK_API_KEY is missing from Streamlit secrets. Please configure it in"
        " your secrets.toml file."
    )
    st.stop()


@st.cache_resource
def get_volcengine_client():
    return OpenAI(
        api_key=st.secrets["ARK_API_KEY"],
        base_url="https://ark.cn-beijing.volces.com/api/v3",
    )


@st.cache_data
def load_knowledge_base():
    if os.path.exists("6sigmasemi_data.txt"):
        with open("6sigmasemi_data.txt", "r", encoding="utf-8") as f:
            return f.read()
    return "No product data file found."


client = get_volcengine_client()
company_data = load_knowledge_base()

for idx, message in enumerate(st.session_state.messages):
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message["role"] == "assistant":
            if "source" in message:
                st.caption(f"{t['source']} {message['source']}")
            st.feedback("thumbs", key=f"feedback_{idx}")

st.markdown(t["quick_title"])
col1, col2, col3 = st.columns(3)
quick_prompt = None

with col1:
    if st.button(t["q1_label"], use_container_width=True):
        quick_prompt = t["q1_prompt"]
with col2:
    if st.button(t["q2_label"], use_container_width=True):
        quick_prompt = t["q2_prompt"]
with col3:
    if st.button(t["q3_label"], use_container_width=True):
        quick_prompt = t["q3_prompt"]

chat_input = st.chat_input(t["chat_input"])
prompt = quick_prompt if quick_prompt else chat_input

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner(t["spinner"]):
            try:
                target_lang = st.session_state.selected_language
                lang_note = (
                    "Traditional Chinese (Cantonese/Hong Kong style)"
                    if target_lang == "Hong Kongnese"
                    else (
                        "Simplified Chinese"
                        if target_lang == "Chinese"
                        else target_lang
                    )
                )

                system_instruction = (
                    "You are a helpful assistant for 6 Sigma Semiconductor"
                    f" (https://www.6sigmasemi.com). LANGUAGE RULE: You MUST"
                    f" respond strictly in {lang_note}. You can answer general"
                    " questions as well as provide information about 6 Sigma"
                    " Semiconductor products, datasheets, chip specifications,"
                    " power management, and technical integration based on the"
                    " company data provided below.\n\n"
                    f"COMPANY WEBSITE DATA:\n{company_data}"
                )

                api_messages = [{"role": "system", "content": system_instruction}]
                for m in st.session_state.messages:
                    api_messages.append({"role": m["role"], "content": m["content"]})

                response = client.chat.completions.create(
                    model="doubao-seed-2-1-lite-260915",
                    messages=api_messages,
                )
                answer = response.choices[0].message.content

                source_ref = "https://www.6sigmasemi.com"
                if "www.6sigmasemi.com" in company_data:
                    source_ref = "https://www.6sigmasemi.com (Official Knowledge Base)"

                st.markdown(answer)
                st.caption(f"{t['source']} {source_ref}")
                st.feedback(
                    "thumbs", key=f"feedback_{len(st.session_state.messages)}"
                )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "source": source_ref,
                })

            except Exception as e:
                st.error(f"An error occurred: {e}")
