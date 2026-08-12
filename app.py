import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import math

# Set up page configuration
st.set_page_config(page_title="Ge'ez Calendar Abugida Concentric Wheel", layout="wide")

# Session State Initialization for Theme Switcher
if "theme_mode" not in st.session_state:
    st.session_state["theme_mode"] = "emerald"

# Theme Selector Sidebar Option
with st.sidebar:
    st.header("⚙️ Settings")
    
    # Theme Toggle Switcher Button
    theme_choice = st.radio(
        "🎨 Select Page Theme",
        options=["Emerald & Gold 👑", "Midnight Sapphire 🌌"],
        index=0 if st.session_state["theme_mode"] == "emerald" else 1,
        help="Switch between Emerald & Gold and Midnight Sapphire global themes."
    )
    st.session_state["theme_mode"] = "emerald" if "Emerald" in theme_choice else "sapphire"
    st.markdown("---")

# Dynamic Theme Variable Assignments
if st.session_state["theme_mode"] == "emerald":
    # Emerald & Gold Color Palette Variables
    bg_app = "#022c22"
    text_color = "#ecfdf5"
    card_bg = "linear-gradient(135deg, #064e3b 0%, #022c22 100%)"
    card_border = "#10b981"
    gold_accent = "#f59e0b"
    title_grad = "linear-gradient(135deg, #f59e0b 0%, #fbbf24 50%, #10b981 100%)"
    sidebar_bg = "linear-gradient(180deg, #022c22 0%, #064e3b 100%)"
    btn_bg = "#065f46"
    btn_text = "#ecfdf5"
    btn_hover_bg = "#f59e0b"
    btn_hover_text = "#022c22"
    badge_bg = "#064e3b"
else:
    # Midnight Sapphire Palette Variables
    bg_app = "#0b0f19"
    text_color = "#f1f5f9"
    card_bg = "linear-gradient(135deg, #1e293b 0%, #0f172a 100%)"
    card_border = "#38bdf8"
    gold_accent = "#38bdf8"
    title_grad = "linear-gradient(135deg, #38bdf8 0%, #818cf8 50%, #c084fc 100%)"
    sidebar_bg = "linear-gradient(180deg, #0f172a 0%, #1e293b 100%)"
    btn_bg = "#1e293b"
    btn_text = "#f8fafc"
    btn_hover_bg = "#38bdf8"
    btn_hover_text = "#0f172a"
    badge_bg = "#1e293b"

# Inject Global Dynamic CSS Based on Active Theme
st.markdown(f"""
<style>
    /* Global App Background and Base Font */
    .stApp {{
        background-color: {bg_app} !important;
        color: {text_color} !important;
    }}
    
    /* Page Title Gradient Styling */
    h1 {{
        background: {title_grad};
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800 !important;
        margin-bottom: 0.2rem !important;
    }}

    /* Subheaders Styling */
    h2, h3, h4 {{
        color: {gold_accent} !important;
        font-weight: 700 !important;
    }}

    /* Sidebar Dark Dynamic Theme */
    section[data-testid="stSidebar"] {{
        background: {sidebar_bg} !important;
        border-right: 2px solid {card_border} !important;
        box-shadow: 4px 0 24px rgba(0, 0, 0, 0.4);
    }}
    section[data-testid="stSidebar"] * {{
        color: {text_color} !important;
    }}
    section[data-testid="stSidebar"] .stSelectbox label,
    section[data-testid="stSidebar"] .stTextInput label,
    section[data-testid="stSidebar"] .stRadio label,
    section[data-testid="stSidebar"] .stSlider label {{
        color: {gold_accent} !important;
        font-weight: 700;
    }}
    section[data-testid="stSidebar"] input {{
        background-color: #022c22 !important;
        color: #f8fafc !important;
        border: 1px solid {card_border} !important;
        border-radius: 8px !important;
    }}

    /* Dynamic Inspection & Dynamic Card Theme */
    .grid-inspect-card {{
        background: {card_bg};
        border: 2px solid {card_border};
        border-radius: 12px;
        padding: 18px 22px;
        margin-bottom: 20px;
        box-shadow: 0 4px 20px rgba(16, 185, 129, 0.25);
    }}
    .grid-inspect-card hr {{
        border-color: {card_border} !important;
        margin: 12px 0;
    }}
    .inspect-accent-text {{
        color: {gold_accent} !important;
    }}
    .inspect-badge {{
        background-color: {badge_bg} !important;
        color: {gold_accent} !important;
        padding: 6px 14px;
        border-radius: 8px;
        font-weight: bold;
        font-size: 14px;
        border: 1px solid {card_border};
    }}

    /* Dynamic Pop-out Drawer Box Styling */
    .popout-drawer {{
        background: {card_bg};
        border: 2px solid {gold_accent};
        border-radius: 12px;
        padding: 14px 16px;
        margin: 10px 0 16px 0;
        box-shadow: 0 8px 24px rgba(245, 158, 11, 0.25);
    }}

    .popout-title {{
        color: {gold_accent};
        font-weight: 800;
        font-size: clamp(14px, 2vw, 17px);
        margin-bottom: 10px;
        display: flex;
        align-items: center;
        gap: 8px;
    }}

    /* Custom Dynamic Theme for Streamlit Static Tables (st.table) */
    div[data-testid="stTable"] table {{
        background: {card_bg} !important;
        border: 2px solid {card_border} !important;
        border-radius: 10px !important;
        overflow: hidden !important;
        color: {text_color} !important;
    }}

    div[data-testid="stTable"] thead tr th {{
        background: #022c22 !important;
        color: {gold_accent} !important;
        font-size: 15px !important;
        font-weight: 800 !important;
        border-bottom: 2px solid {card_border} !important;
        text-align: center !important;
        padding: 10px !important;
    }}

    div[data-testid="stTable"] tbody tr td {{
        border-bottom: 1px solid #059669 !important;
        color: {text_color} !important;
        font-weight: 600 !important;
        text-align: center !important;
        padding: 8px 12px !important;
    }}

    div[data-testid="stTable"] tbody tr:last-child td {{
        background-color: rgba(245, 158, 11, 0.25) !important;
        color: #fef08a !important;
        font-weight: 800 !important;
        font-size: 15px !important;
        border-top: 2px solid {gold_accent} !important;
    }}

    div[data-testid="stTable"] tbody tr:hover {{
        background-color: rgba(245, 158, 11, 0.15) !important;
    }}

    /* Streamlit Download Buttons Styling */
    div.stDownloadButton > button {{
        background-color: {btn_bg} !important;
        color: {btn_text} !important;
        border: 1px solid {card_border} !important;
        border-radius: 8px !important;
        font-weight: bold !important;
        transition: all 0.2s ease-in-out !important;
    }}
    div.stDownloadButton > button:hover {{
        background-color: {btn_hover_bg} !important;
        color: {btn_hover_text} !important;
        border-color: {gold_accent} !important;
        box-shadow: 0 4px 12px rgba(245, 158, 11, 0.4) !important;
    }}

    /* 33 Base Letter Grid & Pop-out Orders Styling */
    .amharic-grid-wrapper div[data-testid="stHorizontalBlock"] {{
        gap: 6px !important;
        flex-wrap: nowrap !important;
    }}

    .amharic-grid-wrapper div[data-testid="column"] {{
        min-width: 0 !important;
        flex: 1 1 0% !important;
        padding: 0 !important;
    }}

    /* Base Grid Buttons Rules */
    .amharic-grid-wrapper .stButton > button {{
        width: 100% !important;
        min-width: 0 !important;
        padding: 8px 0px !important;
        font-size: clamp(14px, 2.5vw, 18px) !important;
        font-weight: 700 !important;
        background-color: {btn_bg} !important;
        color: {btn_text} !important;
        border: 1px solid {card_border} !important;
        border-radius: 8px !important;
        transition: all 0.15s ease-in-out !important;
        touch-action: manipulation;
    }}

    .amharic-grid-wrapper .stButton > button p,
    .amharic-grid-wrapper .stButton > button div,
    .amharic-grid-wrapper .stButton > button span {{
        color: {btn_text} !important;
        font-weight: 700 !important;
    }}

    .amharic-grid-wrapper .stButton > button:hover {{
        background-color: {btn_hover_bg} !important;
        color: {btn_hover_text} !important;
        border-color: {gold_accent} !important;
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(245, 158, 11, 0.4);
    }}

    .amharic-grid-wrapper .stButton > button:hover p,
    .amharic-grid-wrapper .stButton > button:hover div,
    .amharic-grid-wrapper .stButton > button:hover span {{
        color: {btn_hover_text} !important;
    }}

    /* Order Header Label Styling inside Pop-out Drawer */
    .order-label {{
        text-align: center;
        font-size: clamp(10px, 1.6vw, 13px);
        font-weight: 700;
        color: #a7f3d0;
        margin-bottom: 4px;
    }}

    /* Sidebar Planet Info Box Styling */
    .planet-card {{
        background: {card_bg};
        border: 1px solid {card_border};
        border-radius: 10px;
        padding: 12px 14px;
        margin-top: 10px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.4);
    }}
    .planet-card-title {{
        color: {gold_accent};
        font-weight: 800;
        font-size: 16px;
        margin-bottom: 6px;
    }}
</style>
""", unsafe_allow_html=True)

st.title("🎡 Concentric Abugida Calendar Wheel (182 Letters + Dynamic Theme)")
st.write("Select a year and calendar cycle. Type a sentence in the sidebar to flash matching letters, or click any base letter in the **33-Letter Amharic Matrix** below to pop out its 7 vowel orders.")

# Default target letters
DEFAULT_BLUE_LETTERS = {"አ", "ቡ", "ጊ", "ዳ", "ሄ", "ዉ", "ው", "ዞ"}

# Weekday and Planet assignments dictionary
ABUGIDA_WEEKDAYS = {
    "አ": "እሁድ (Sunday)", "ቡ": "ሰኞ (Monday)", "ጊ": "ማክሰኞ (Tuesday)",
    "ዳ": "ረቡዕ (Wednesday)", "ሄ": "ሐሙስ (Thursday)", "ዉ": "አርብ (Friday)",
    "ው": "አርብ (Friday)", "ዞ": "ቅዳሜ (Saturday)"
}

ABUGIDA_PLANETS = {
    "አ": "ሸምሽ (Sun)", "ቡ": "ቀመር (Moon)", "ጊ": "መሪኅ (Mars)",
    "ዳ": "ዐጣርድ (Mercury)", "ሄ": "መሽተሪ (Jupiter)", "ዉ": "ዝሁራ (Venus)",
    "ው": "ዝሁራ (Venus)", "ዞ": "ዙሐል (Saturn)"
}

# Planet Descriptions
PLANET_EXPLANATIONS = {
    "አ": {"name": "ሸምሽ (Sun / Sol)", "day": "እሁድ (Sunday)", "symbol": "☀️", "description": "<b>ሸምሽ (ፀሐይ)</b> የብርሃን፣ የሕይወት እና የአመራር መሠረት ነው። በሐሳበ ዘመን እና በኮከብ ቆጠራ የፍጥረት መጀመሪያ፣ የዕውቀት እና የጽናት ምልክት ተደርጎ ይወሰዳል።"},
    "ቡ": {"name": "ቀመር (Moon / Luna)", "day": "ሰኞ (Monday)", "symbol": "🌙", "description": "<b>ቀመር (ጨረቃ)</b> የሌሊት ብርሃን፣ የምሥጢር፣ የእርጋታ እና የውኃ/ፈሳሽ እንቅስቃሴዎች መሪ ነው። በስሜት፣ በለውጥ እና በአእምሮ ሕይወት ላይ ከፍተኛ ተፅዕኖ አለው።"},
    "ጊ": {"name": "መሪኅ (Mars)", "day": "ማክሰኞ (Tuesday)", "symbol": "♂️", "description": "<b>መሪኅ (ቀይ ኮከብ)</b> የኃይል፣ የውጊያ፣ የጽናት እና የቁርጠኝነት ምልክት ነው። የሙቀት፣ የድፍረት እና የሞራል ጥንካሬን ይወክላል።"},
    "ዳ": {"name": "ዐጣርድ (Mercury)", "day": "ረቡዕ (Wednesday)", "symbol": "☿️", "description": "<b>ዐጣርድ (መልእክተኛው)</b> የጥበብ፣ የንግግር፣ የትምህርት እና የምርምር ኮከብ ነው። የፈጣን አእምሮ፣ የዕውቀት መለዋወጥ እና የስልጣኔ መገለጫ ነው።"},
    "ሄ": {"name": "መሽተሪ (Jupiter)", "day": "ሐሙስ (Thursday)", "symbol": "♃", "description": "<b>መሽተሪ (ታላቁ በጎ አድራጊ)</b> የደግነት፣ የሀብት፣ የፍትሕ እና የሃይማኖታዊ ጥበብ መሪ ነው። ስፋትን፣ ዕድልን እና በረከትን ያመጣል።"},
    "ዉ": {"name": "ዝሁራ (Venus)", "day": "አርብ (Friday)", "symbol": "♀️", "description": "<b>ዝሁራ (የብርሃን ኮከብ)</b> የውበት፣ የፍቅር፣ የኪነ-ጥበብ እና የሰላም ምልክት ነው። የጧት/የምሽት ኮከብ በመባል የሚታወቅ ሲሆን የማኅበራዊ ስምምነት መግለጫ ነው።"},
    "ዞ": {"name": "ዙሐል (Saturn)", "day": "ቅዳሜ (Saturday)", "symbol": "♄", "description": "<b>ዙሐል (የጊዜ መሪ)</b> የጊዜ፣ የሥርዓት፣ የትዕግሥት እና የጥልቀት መሪ ነው። የሥራ ውጤትን፣ የሕግ የበላይነትን እና የዕድሜ ልምድን የሚያንፀባርቅ ታላቅ ኮከብ ነው።"}
}

# Base 26 Consonant Matrix for Traditional 182-letter Wheel
geez_alphabet = [
    ["አ", "ኡ", "ኢ", "ኣ", "ኤ", "እ", "ኦ"],
    ["በ", "ቡ", "ቢ", "ባ", "ቤ", "ብ", "ቦ"],
    ["ገ", "ጉ", "ጊ", "ጋ", "ጌ", "ግ", "ጎ"],
    ["ደ", "ዱ", "ዲ", "ዳ", "ዴ", "ድ", "ዶ"],
    ["ሀ", "ሁ", "ሂ", "ሃ", "ሄ", "ህ", "ሆ"],
    ["ወ", "ዉ", "ዊ", "ዋ", "ዌ", "ው", "ዎ"],
    ["ዘ", "ዙ", "ዚ", "ዛ", "ዜ", "ዝ", "ዞ"],
    ["ሐ", "ሑ", "ሒ", "ሓ", "ሔ", "ሕ", "ሖ"],
    ["ጠ", "ጡ", "ጢ", "ጣ", "ጤ", "ጥ", "ጦ"],
    ["የ", "ዩ", "ዪ", "ያ", "ዬ", "ይ", "ዮ"],
    ["ከ", "ኩ", "ኪ", "ካ", "ኬ", "ክ", "ኮ"],
    ["ለ", "ሉ", "ሊ", "ላ", "ሌ", "ል", "ሎ"],
    ["መ", "ሙ", "ሚ", "ማ", "ሜ", "ም", "ሞ"],
    ["ነ", "ኑ", "ኒ", "ና", "ኔ", "ን", "ኖ"],
    ["ሠ", "ሡ", "ሢ", "ሣ", "ሤ", "ሥ", "ሦ"],
    ["ዐ", "ዑ", "ዒ", "ዓ", "ዔ", "ዕ", "ዖ"],
    ["ፈ", "ፉ", "ፊ", "ፋ", "ፌ", "ፍ", "ፎ"],
    ["ጸ", "ጹ", "ጺ", "ጻ", "ጼ", "ጽ", "ጾ"],
    ["ቀ", "ቁ", "ቂ", "ቃ", "ቄ", "ቅ", "ቆ"],
    ["ረ", "ሩ", "ሪ", "ራ", "ሬ", "ር", "ሮ"],
    ["ሰ", "ሱ", "ሲ", "ሳ", "ሴ", "ስ", "ሶ"],
    ["ተ", "ቱ", "ቲ", "ታ", "ቴ", "ት", "ቶ"],
    ["ኀ", "ኁ", "ኃ", "ኋ", "ኄ", "ኅ", "ኆ"],
    ["ፀ", "ፁ", "ፂ", "ፃ", "ፄ", "ፅ", "ፆ"],
    ["ጰ", "ጱ", "ጲ", "ጳ", "ጴ", "ጵ", "ጶ"],
    ["ፐ", "ፑ", "ፒ", "ፓ", "ፔ", "ፕ", "ፖ"]
]

# Complete 33 x 7 Amharic Fidäl Array
amharic_33x7_alphabet = [
    ["ሀ", "ሁ", "ሂ", "ሃ", "ሄ", "ህ", "ሆ"],
    ["ለ", "ሉ", "ሊ", "ላ", "ሌ", "ል", "ሎ"],
    ["ሐ", "ሑ", "ሒ", "ሓ", "ሔ", "ሕ", "ሖ"],
    ["መ", "ሙ", "ሚ", "ማ", "ሜ", "ም", "ሞ"],
    ["ሠ", "ሡ", "ሢ", "ሣ", "ሤ", "ሥ", "ሦ"],
    ["ረ", "ሩ", "ሪ", "ራ", "ሬ", "ር", "ሮ"],
    ["ሰ", "ሱ", "ሲ", "ሳ", "ሴ", "ስ", "ሶ"],
    ["ሸ", "ሹ", "ሺ", "ሻ", "ሼ", "ሽ", "ሾ"],
    ["ቀ", "ቁ", "ቂ", "ቃ", "ቄ", "ቅ", "ቆ"],
    ["በ", "ቡ", "ቢ", "ባ", "ቤ", "ብ", "ቦ"],
    ["ተ", "ቱ", "ቲ", "ታ", "ቴ", "ት", "ቶ"],
    ["ቸ", "ቹ", "ቺ", "ቻ", "ቼ", "ች", "ቾ"],
    ["ኀ", "ኁ", "ኂ", "ኃ", "ኄ", "ኅ", "ኆ"],
    ["ነ", "ኑ", "ኒ", "ና", "ኔ", "ን", "ኖ"],
    ["ኘ", "ኙ", "ኚ", "ኛ", "ኜ", "ኝ", "ኞ"],
    ["አ", "ኡ", "ኢ", "ኣ", "ኤ", "እ", "ኦ"],
    ["ከ", "ኩ", "ኪ", "ካ", "ኬ", "ክ", "ኮ"],
    ["ኸ", "ኹ", "ኺ", "ኻ", "ኼ", "ኽ", "ኾ"],
    ["ወ", "ዉ", "ዊ", "ዋ", "ዌ", "ው", "ዎ"],
    ["ዐ", "ዑ", "ዒ", "ዓ", "ዔ", "ዕ", "ዖ"],
    ["ዘ", "ዙ", "ዚ", "ዛ", "ዜ", "ዝ", "ዞ"],
    ["ዠ", "ዡ", "ዢ", "ዣ", "ዤ", "ዥ", "ዦ"],
    ["የ", "ዩ", "ዪ", "ያ", "ዬ", "ይ", "ዮ"],
    ["ደ", "ዱ", "ዲ", "ዳ", "ዴ", "ድ", "ዶ"],
    ["ጀ", "ጁ", "ጂ", "ጃ", "ጄ", "ጅ", "ጆ"],
    ["ገ", "ጉ", "ጊ", "ጋ", "ጌ", "ግ", "ጎ"],
    ["ጠ", "ጡ", "ጢ", "ጣ", "ጤ", "ጥ", "ጦ"],
    ["ጨ", "ጩ", "ጪ", "ጫ", "ጬ", "ጭ", "ጮ"],
    ["ጰ", "ጱ", "ጲ", "ጳ", "ጴ", "ጵ", "ጶ"],
    ["ጸ", "ጹ", "ጺ", "ጻ", "ጼ", "ጽ", "ጾ"],
    ["ፀ", "ፁ", "ፂ", "ፃ", "ፄ", "ፅ", "ፆ"],
    ["ፈ", "ፉ", "ፊ", "ፋ", "ፌ", "ፍ", "ፎ"],
    ["ፐ", "ፑ", "ፒ", "ፓ", "ፔ", "ፕ", "ፖ"]
]

base_to_orders = {row[0]: row for row in amharic_33x7_alphabet}

row_letter_base_names = [
    "አልፍ", "በይት", "ገመል", "ድልት", "ሀዉይ", "ዋዌ", "ዛይ",
    "ሐውት", "ጠይት", "የማን", "ካፍ", "ለዉይ", "ማይ", "ነሐስ",
    "ሳሜክ", "ዐይን", "ፈፍ", "ጻዴ", "ቆፍ", "ርእስ", "ሠዉት",
    "ታዊ", "ኀርም", "ፀሐይ", "ጰይት", "ፕኔፍማቶስ"
]

order_names = ["ግዕዝ", "ካዕብ", "ሣልስ", "ራብዕ", "ኃምስ", "ሳድስ", "ሳብዕ"]
row_direct_values = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 200, 300, 400, 500, 600, 700, 800]
row_reverse_values = row_direct_values[::-1]
row_straight_values = list(range(1, 27))

row_cumulative_values = []
running_total = 0
for val in row_direct_values:
    running_total += val
    row_cumulative_values.append(running_total)

row_square_values = [val ** 2 for val in row_direct_values]

map_letter_names = {}
map_direct_values = {}
map_reverse_values = {}
map_straight_values = {}
map_cumulative_values = {}
map_square_values = {}

for r_idx, row in enumerate(geez_alphabet):
    base_name = row_letter_base_names[r_idx]
    d_val = row_direct_values[r_idx]
    r_val = row_reverse_values[r_idx]
    s_val = row_straight_values[r_idx]
    c_val = row_cumulative_values[r_idx]
    sq_val = row_square_values[r_idx]
    
    for c_idx, letter in enumerate(row):
        full_letter_name = f"{base_name} {order_names[c_idx]}"
        map_letter_names[letter] = full_letter_name
        map_direct_values[letter] = d_val
        map_reverse_values[letter] = r_val
        map_straight_values[letter] = s_val
        map_cumulative_values[letter] = c_val
        map_square_values[letter] = sq_val

# Dynamic Abugida Base Name Value Calculation
base_abugida_triplets = {}
map_abugida_values = {}

for r_idx, row in enumerate(geez_alphabet):
    base_char = row[0]
    base_name = row_letter_base_names[r_idx]
    
    # Sum direct values of letters forming base_name
    char_vals = [map_direct_values.get(ch, 0) for ch in base_name]
    total_val = sum(char_vals)
    formula_str = "+".join(str(v) for v in char_vals)
    text_str = "+".join(list(base_name))
    
    base_abugida_triplets[base_char] = {
        "value": total_val,
        "formula": formula_str,
        "text": text_str,
        "base_name": base_name
    }
    
    for letter in row:
        map_abugida_values[letter] = total_val

flattened_letters = [letter for row in geez_alphabet for letter in row]

year_metadata = {
    2012: {"start_weekday_idx": 0, "is_leap": True},
    2013: {"start_weekday_idx": 2, "is_leap": False},
    2014: {"start_weekday_idx": 3, "is_leap": False},
    2015: {"start_weekday_idx": 4, "is_leap": True},
    2016: {"start_weekday_idx": 6, "is_leap": False},
    2017: {"start_weekday_idx": 0, "is_leap": False},
    2018: {"start_weekday_idx": 1, "is_leap": True},
    2019: {"start_weekday_idx": 3, "is_leap": False},
    2020: {"start_weekday_idx": 4, "is_leap": False},
}

weekdays = ["ረቡዕ", "ሐሙስ", "አርብ", "ቅዳሜ", "እሑድ", "ሰኞ", "ማክሰኞ"]

def generate_cycle_1(start_weekday_idx):
    months = ["መስከረም", "ጥቅምት", "ሕዳር", "ታኅሣሥ", "ጥር", "የካቲት", "መጋቢት"]
    calendar_mapping = []
    weekday_index = start_weekday_idx
    for month in months:
        for day in range(1, 31):
            day_name = weekdays[weekday_index]
            calendar_mapping.append(f"{month} {day} ፤ {day_name}")
            weekday_index = (weekday_index + 1) % 7
            if month == "መጋቢት" and day == 2:
                return calendar_mapping
    return calendar_mapping

def generate_cycle_2(start_weekday_idx, is_leap):
    months = ["መጋቢት", "ሚያዝያ", "ግንቦት", "ሰኔ", "ሐምሌ", "ነሐሴ", "ጳግሜ"]
    calendar_mapping = []
    weekday_index = start_weekday_idx  
    for month in months:
        max_days = 6 if (month == "ጳግሜ" and is_leap) else (5 if month == "ጳግሜ" else 30)
        start_day = 3 if month == "መጋቢት" else 1
        for day in range(start_day, max_days + 1):
            day_name = weekdays[weekday_index]
            calendar_mapping.append(f"{month} {day} ፤ {day_name}")
            weekday_index = (weekday_index + 1) % 7
    while len(calendar_mapping) < 182:
        calendar_mapping.append("ትርፍ ፊደል (No Day)")
    return calendar_mapping

track_colors = [
    "#016106b9",  # 1st Order / ግዕዝ
    "#15A00844",  # 2nd Order / ካዕብ
    "#f2ffcdad",  # 3rd Order / ሣልስ
    "#ecdd0c93",  # 4th Order / ራብዕ
    "#ffedd2df",  # 5th Order / ኃምስ
    "#F34D2350",  # 6th Order / ሳድስ
    "#F80F0F92"   # 7th Order / ሳብዕ
]
# Sidebar Settings
with st.sidebar:
    selected_year = st.selectbox(
        "📅 Select Year (E.C.)",
        options=list(year_metadata.keys()),
        format_func=lambda x: f"{x} E.C.",
        index=1
    )
    selected_cycle = st.toggle("🔄 Switch Calendar Cycle", value=False)
    
    st.markdown("---")
    st.subheader("✍️ Sentence Date Converter")
    input_sentence = st.text_input("Type an Amharic sentence (e.g., አቡጊዳ):", value="አቡጊዳ")

    st.markdown("---")
    st.subheader("🪐 አቡጊዳ 7-Letter Attributes")
    abugida_attr_df = pd.DataFrame([
        {"ፊደል": "አ", "ዕለት (Day)": "እሁድ", "ኮከብ (Planet)": "ሸምሽ (Sun)"},
        {"ፊደል": "ቡ", "ዕለት (Day)": "ሰኞ", "ኮከብ (Planet)": "ቀመር (Moon)"},
        {"ፊደል": "ጊ", "ዕለት (Day)": "ማክሰኞ", "ኮከብ (Planet)": "መሪኅ (Mars)"},
        {"ፊደል": "ዳ", "ዕለት (Day)": "ረቡዕ", "ኮከብ (Planet)": "ዐጣርድ (Mercury)"},
        {"ፊደል": "ሄ", "ዕለት (Day)": "ሐሙስ", "ኮከብ (Planet)": "መሽተሪ (Jupiter)"},
        {"ፊደል": "ዉ", "ዕለት (Day)": "አርብ", "ኮከብ (Planet)": "ዝሁራ (Venus)"},
        {"ፊደል": "ው", "ዕለት (Day)": "አርብ", "ኮከብ (Planet)": "ዝሁራ (Venus)"},
        {"ፊደል": "ዞ", "ዕለት (Day)": "ቅዳሜ", "ኮከብ (Planet)": "ዙሐል (Saturn)"}
    ])
    st.dataframe(abugida_attr_df, use_container_width=True, hide_index=True)

    st.markdown("🔍 **ለበለጠ ማብራሪያ ፊደል ይምረጡ (Click Letter for Planet Details):**")
    selected_planet_letter = st.radio("Select Letter:", options=["አ", "ቡ", "ጊ", "ዳ", "ሄ", "ዉ", "ዞ"], horizontal=True)
    
    p_info = PLANET_EXPLANATIONS.get(selected_planet_letter, PLANET_EXPLANATIONS["አ"])
    st.markdown(f"""
    <div class="planet-card">
        <div class="planet-card-title">{p_info['symbol']} {selected_planet_letter} ➔ {p_info['name']}</div>
        <div style="color: #94a3b8; font-size: 12px; margin-bottom: 6px;"><b>ዕለት (Day):</b> {p_info['day']}</div>
        <div class="planet-card-sub">{p_info['description']}</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.subheader("🌌 Orbit Control Panel")
    enable_orbit = st.toggle("✨ Enable Center Orbital Motion", value=True)
    orbit_speed = st.slider("⚡ Orbit Speed", min_value=1, max_value=10, value=3) if enable_orbit else 0
    alternate_orbit = st.checkbox("🔄 Alternate Orbit Direction per Ring", value=True) if enable_orbit else False

    ring_rotations = []
    with st.expander("🎛️ Manual Angle Offsets", expanded=False):
        for r_idx in range(7):
            key = f"ring_rot_{r_idx}"
            if key not in st.session_state:
                st.session_state[key] = 0
            angle = st.slider(f"Ring {r_idx+1}", min_value=0, max_value=360, value=st.session_state[key], key=key)
            ring_rotations.append(angle)

# Calendar Logic setup
meta = year_metadata[selected_year]
cycle_1_days = generate_cycle_1(meta["start_weekday_idx"])
cycle_2_days = generate_cycle_2(meta["start_weekday_idx"], meta["is_leap"])

map_cycle_1 = dict(zip(flattened_letters, cycle_1_days))
map_cycle_2 = dict(zip(flattened_letters, cycle_2_days))
current_map = map_cycle_2 if selected_cycle else map_cycle_1

highlighted_chars = list(input_sentence.replace(" ", ""))

def convert_df_to_csv(df):
    return df.to_csv(index=False).encode('utf-8-sig')

# ---------------------------------------------------------------------
# MAPPED SENTENCE TIMELINE MATRIX (PROGRESSIVE STEP-BY-STEP TABLES)
# WITH AUTOMATIC NUMERICAL SUM ROW & METRICS CALCULATION
# ---------------------------------------------------------------------
if input_sentence.strip():
    st.subheader("📋 Mapped Sentence Timeline Matrices (Progressive Breakdowns)")
    
    all_combined_dfs = []

    for i in range(1, len(highlighted_chars) + 1):
        substring_chars = highlighted_chars[:i]
        
        cols_data = []
        for char in substring_chars:
            date_match = current_map.get(char, "Not in 182 Base Set")
            
            char_name = map_letter_names.get(char, "Extended Character")
            char_direct = map_direct_values.get(char, 0)
            char_reverse = map_reverse_values.get(char, 0)
            char_straight = map_straight_values.get(char, 0)
            char_cumul = map_cumulative_values.get(char, 0)
            char_sq = map_square_values.get(char, 0)
            char_abugida = map_abugida_values.get(char, 0)
            
            cols_data.append({
                "Table Step": f"Table {i}",
                "Letter": char,
                "Letter Name": char_name,
                "Direct Value (1➔800)": char_direct,
                "Reverse Value (800➔1)": char_reverse,
                "Straight Value (1➔26)": char_straight,
                "Cumulative Sum": char_cumul,
                "Square Value": char_sq,
                "Abugida Value (አበገደ)": char_abugida,
                "Assigned Date": date_match
            })
        
        df_table = pd.DataFrame(cols_data)
        all_combined_dfs.append(df_table)

    if all_combined_dfs:
        combined_df = pd.concat(all_combined_dfs, ignore_index=True)
        st.download_button(
            label="📥 Download All Timeline Matrices (Combined CSV)",
            data=convert_df_to_csv(combined_df),
            file_name=f"all_timeline_matrices_{input_sentence}.csv",
            mime="text/csv",
            key="download_all_matrices"
        )
        st.markdown("")

    for i, df_table in enumerate(all_combined_dfs, start=1):
        substring_str = ''.join(highlighted_chars[:i])
        st.markdown(f"#### 🔹 Table {i}: First {i} Character{'s' if i > 1 else ''} (`{substring_str}`)")
        
        display_df = df_table.drop(columns=["Table Step"]).copy()
        
        # Calculate sums of all numerical columns for Table i
        sum_direct = df_table["Direct Value (1➔800)"].sum()
        sum_reverse = df_table["Reverse Value (800➔1)"].sum()
        sum_straight = df_table["Straight Value (1➔26)"].sum()
        sum_cumul = df_table["Cumulative Sum"].sum()
        sum_square = df_table["Square Value"].sum()
        sum_abugida = df_table["Abugida Value (አበገደ)"].sum()
        
        # Create explicit TOTAL SUM row
        sum_row = pd.DataFrame([{
            "Letter": "∑ (ድምር)",
            "Letter Name": "TOTAL SUM OF NUMBERS",
            "Direct Value (1➔800)": sum_direct,
            "Reverse Value (800➔1)": sum_reverse,
            "Straight Value (1➔26)": sum_straight,
            "Cumulative Sum": sum_cumul,
            "Square Value": sum_square,
            "Abugida Value (አበገደ)": sum_abugida,
            "Assigned Date": "—"
        }])
        
        # Format dates for regular rows
        display_df["Assigned Date"] = display_df["Assigned Date"].apply(
            lambda x: f"✨ {x} ✨" if x != "Not in 182 Base Set" else x
        )
        
        # Append TOTAL SUM row at the bottom of the table
        display_table_with_sum = pd.concat([display_df, sum_row], ignore_index=True)
        
        # Display the main table including sum row
        st.table(display_table_with_sum)
        
        # Show key numerical sum metric boxes directly under each table
        st.caption(f"📊 **Table {i} Numerical Column Sums Summary (`{substring_str}`):**")
        col1, col2, col3, col4, col5, col6 = st.columns(6)
        col1.metric("Direct Sum", f"{sum_direct:,}")
        col2.metric("Reverse Sum", f"{sum_reverse:,}")
        col3.metric("Straight Sum", f"{sum_straight:,}")
        col4.metric("Cumulative Sum", f"{sum_cumul:,}")
        col5.metric("Square Sum", f"{sum_square:,}")
        col6.metric("Abugida Sum", f"{sum_abugida:,}")
        
        st.download_button(
            label=f"📥 Download Table {i} CSV (`{substring_str}`)",
            data=convert_df_to_csv(df_table.drop(columns=["Table Step"])),
            file_name=f"timeline_table_{i}_{substring_str}.csv",
            mime="text/csv",
            key=f"download_table_{i}"
        )
        st.markdown("---")

# SVG Concentric Wheel Setup
svg_width, svg_height = 760, 760
cx, cy = svg_width / 2, svg_height / 2
inner_radius = 65
outer_radius = 360
num_rings = 7
ring_width = (outer_radius - inner_radius) / num_rings
num_spokes = len(geez_alphabet)  

svg_rings = []
for r in range(num_rings):
    r1 = inner_radius + (r * ring_width)
    r2 = r1 + ring_width
    ring_elements = []
    order_idx = (num_rings - 1) - r
    base_track_color = track_colors[order_idx % len(track_colors)]
    
    for s in range(num_spokes):
        letter = geez_alphabet[s][order_idx]
        l_name = map_letter_names.get(letter, "Unknown")
        date_text = current_map.get(letter, "No Data")
        
        angle_start = (s * (360 / num_spokes) - 90) * (math.pi / 180)
        angle_end = ((s + 1) * (360 / num_spokes) - 90) * (math.pi / 180)
        
        x1_inner, y1_inner = cx + r1 * math.cos(angle_start), cy + r1 * math.sin(angle_start)
        x2_inner, y2_inner = cx + r1 * math.cos(angle_end), cy + r1 * math.sin(angle_end)
        x1_outer, y1_outer = cx + r2 * math.cos(angle_start), cy + r2 * math.sin(angle_start)
        x2_outer, y2_outer = cx + r2 * math.cos(angle_end), cy + r2 * math.sin(angle_end)
        
        path_data = f"M {x1_inner:.2f} {y1_inner:.2f} L {x1_outer:.2f} {y1_outer:.2f} A {r2:.2f} {r2:.2f} 0 0 1 {x2_outer:.2f} {y2_outer:.2f} L {x2_inner:.2f} {y2_inner:.2f} A {r1:.2f} {r1:.2f} 0 0 0 {x1_inner:.2f} {y1_inner:.2f} Z"
        
        if letter in highlighted_chars:
            cell_fill, cell_stroke, stroke_width, font_color = "#38ef7d", "#059669", "3px", "#064e3b"
        elif letter in DEFAULT_BLUE_LETTERS:
            cell_fill, cell_stroke, stroke_width, font_color = "#e0f2fe", "#0284c7", "3px", "#0369a1"
        else:
            cell_fill, cell_stroke, stroke_width, font_color = base_track_color, "#cbd5e1", "1px", "#1e293b"
        
        ring_elements.append(f"""
        <g class="cell-group">
            <path d="{path_data}" fill="{cell_fill}" stroke="{cell_stroke}" stroke-width="{stroke_width}">
                <title>{letter} ({l_name}) ➔ Date: {date_text}</title>
            </path>
            <text x="{(cx + ((r1 + r2) / 2) * math.cos((angle_start + angle_end) / 2)):.2f}" 
                  y="{(cy + ((r1 + r2) / 2) * math.sin((angle_start + angle_end) / 2)):.2f}" 
                  font-size="11.5px" font-weight="bold" fill="{font_color}" text-anchor="middle" dominant-baseline="middle">{letter}</text>
        </g>
        """)
    
    transform_attr = "" if enable_orbit else f'transform="rotate({ring_rotations[r]}, {cx:.2f}, {cy:.2f})"'
    svg_rings.append(f'<g id="ring-track-{r+1}" class="track-group ring-track-{r+1}" {transform_attr}>{"".join(ring_elements)}</g>')

orbit_css_rules = []
if enable_orbit:
    base_period = 180 / orbit_speed
    for r in range(num_rings):
        ring_period = base_period * (1.0 + (r * 0.15))
        direction_multiplier = -1 if (alternate_orbit and r % 2 == 1) else 1
        initial_offset = ring_rotations[r]
        end_angle = initial_offset + (360 * direction_multiplier)
        orbit_css_rules.append(f"""
        @keyframes orbit-ring-{r+1} {{ 0% {{ transform: rotate({initial_offset}deg); }} 100% {{ transform: rotate({end_angle}deg); }} }}
        .ring-track-{r+1} {{ animation: orbit-ring-{r+1} {ring_period:.2f}s linear infinite; }}
        """)

html_canvas_payload = f"""
<!DOCTYPE html>
<html>
<head>
    <style>
        body {{ margin: 0; display: flex; justify-content: center; align-items: center; background: transparent; overflow: hidden; }}
        svg {{ width: 100%; height: auto; max-width: {svg_width}px; background: #ffffff; border-radius: 50%; box-shadow: 0 12px 36px rgba(15, 23, 42, 0.4); }}
        .track-group {{ transform-box: view-box; transform-origin: {cx:.2f}px {cy:.2f}px; }}
        {"".join(orbit_css_rules)}
    </style>
</head>
<body>
    <svg viewBox="0 0 {svg_width} {svg_height}">
        {"".join(svg_rings)}
        <circle cx="{cx:.2f}" cy="{cy:.2f}" r="{inner_radius - 28:.2f}" fill="#fef3c7" stroke="#f59e0b" stroke-width="2" />
        <text x="{cx:.2f}" y="{cy:.2f}" font-size="13px" font-weight="800" fill="#b45309" text-anchor="middle" dominant-baseline="middle">፲፰፪</text>
    </svg>
</body>
</html>
"""

# Render Concentric SVG Wheel
components.html(html_canvas_payload, height=780, scrolling=False)

# ---------------------------------------------------------------------
# INTERACTIVE 33 BASE LETTERS + DYNAMIC POP-OUT ORDER DRAWER MATRIX
# ---------------------------------------------------------------------
st.markdown("---")
st.header("🔤 Dynamic 33-Letter Amharic Fidäl Inspector")
st.write("Click any of the **33 base consonants** below to expand its 7 vowel orders inline directly underneath that row. The other 32 letters remain completely visible.")

if "grid_selected_letter" not in st.session_state:
    st.session_state["grid_selected_letter"] = "አ"

if "expanded_base_letter" not in st.session_state:
    st.session_state["expanded_base_letter"] = "አ"

active_char = st.session_state["grid_selected_letter"]
char_date = current_map.get(active_char, "N/A (Outside 182-Wheel Set)")
char_name = map_letter_names.get(active_char, "Extended Amharic Character")
char_direct = map_direct_values.get(active_char, 0)
char_reverse = map_reverse_values.get(active_char, 0)
char_straight = map_straight_values.get(active_char, 0)
char_cumul = map_cumulative_values.get(active_char, 0)
char_sq = map_square_values.get(active_char, 0)
char_abugida = map_abugida_values.get(active_char, 0)
char_day = ABUGIDA_WEEKDAYS.get(active_char, "-")
char_planet = ABUGIDA_PLANETS.get(active_char, "-")

st.markdown(f"""
<div class="grid-inspect-card">
    <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px;">
        <div>
            <span style="font-size: clamp(28px, 5vw, 42px); font-weight: bold; color: {gold_accent}; margin-right: 12px;">{active_char}</span>
            <span style="font-size: clamp(16px, 3vw, 22px); font-weight: 600; color: #ecfdf5;">{char_name}</span>
        </div>
        <div>
            <span class="inspect-badge">
                📅 Date: {char_date}
            </span>
        </div>
    </div>
    <hr>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(110px, 1fr)); gap: 10px; text-align: center;">
        <div><small style="color: #a7f3d0;">Direct (1➔800)</small><br><b style="color: #ffffff;">{char_direct:,}</b></div>
        <div><small style="color: #a7f3d0;">Reverse (800➔1)</small><br><b style="color: #ffffff;">{char_reverse:,}</b></div>
        <div><small style="color: #a7f3d0;">Straight (1➔26)</small><br><b style="color: #ffffff;">{char_straight:,}</b></div>
        <div><small style="color: #a7f3d0;">Cumulative Sum</small><br><b style="color: #ffffff;">{char_cumul:,}</b></div>
        <div><small style="color: #a7f3d0;">Square Value</small><br><b style="color: #ffffff;">{char_sq:,}</b></div>
        <div><small style="color: #a7f3d0;">Abugida Value</small><br><b style="color: #ffffff;">{char_abugida:,}</b></div>
        <div><small style="color: #a7f3d0;">Assigned Day</small><br><b class="inspect-accent-text">{char_day}</b></div>
        <div><small style="color: #a7f3d0;">Planet (ኮከብ)</small><br><b class="inspect-accent-text">{char_planet}</b></div>
    </div>
</div>
""", unsafe_allow_html=True)

base_consonants = [row[0] for row in amharic_33x7_alphabet]

NUM_COLS = 6
base_rows = [base_consonants[i:i + NUM_COLS] for i in range(0, len(base_consonants), NUM_COLS)]

with st.container():
    st.markdown('<div class="amharic-grid-wrapper">', unsafe_allow_html=True)
    
    for row_idx, b_row in enumerate(base_rows):
        cols = st.columns(len(b_row))
        for c_idx, base_char in enumerate(b_row):
            is_active = (base_char == st.session_state["expanded_base_letter"])
            button_label = f"✨ {base_char}" if is_active else base_char
            
            if cols[c_idx].button(button_label, key=f"base_btn_{base_char}"):
                st.session_state["expanded_base_letter"] = base_char
                st.session_state["grid_selected_letter"] = base_char
                st.rerun()

        current_expanded = st.session_state["expanded_base_letter"]
        if current_expanded in b_row:
            orders_list = base_to_orders.get(current_expanded, [])
            st.markdown(f"""
            <div class="popout-drawer">
                <div class="popout-title">
                    <span>✨ 7 Vowel Orders for Base Letter: <b style="color: #ffffff; font-size: 22px;">{current_expanded}</b></span>
                </div>
            """, unsafe_allow_html=True)

            order_cols = st.columns(7)
            for o_idx, variant in enumerate(orders_list):
                with order_cols[o_idx]:
                    st.markdown(f'<div class="order-label">{order_names[o_idx]}</div>', unsafe_allow_html=True)
                    if st.button(variant, key=f"pop_btn_{current_expanded}_{variant}"):
                        st.session_state["grid_selected_letter"] = variant
                        st.rerun()

            st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------------------------------------------------------------
# ISOLATED REFERENCE TABLE UNDER AMHARIC ALPHABETS GRID
# ---------------------------------------------------------------------
st.markdown("---")
st.subheader("🔢 Ge'ez & Amharic Number System Reference")

geez_num_data_raw = [
    (1, "፩", "አንድ", "አሐዱ", "አ"),
    (2, "፪", "ሁለት", "ክልኤቱ", "በ"),
    (3, "፫", "ሦስት", "ሠለስቱ", "ገ"),
    (4, "፬", "አራት", "አርባዕቱ", "ደ"),
    (5, "፭", "አምስት", "ሐምስቱ", "ሀ"),
    (6, "፮", "ስድስት", "ሥድስቱ", "ወ"),
    (7, "፯", "ሰባት", "ሰብዐቱ", "ዘ"),
    (8, "፰", "ስምንት", "ስምንቱ", "ሐ"),
    (9, "፱", "ዘጠኝ", "ተስዐቱ", "ጠ"),
    (10, "፲", "አሥር", "ዐሠርቱ", "የ"),
    (20, "፳", "ሀያ", "ዕሥራ", "ከ"),
    (30, "፴", "ሠላሳ", "ሠላሳ", "ለ"),
    (40, "፵", "አርባ", "አርብዓ", "መ"),
    (50, "፶", "ሃምሳ", "ኃምሳ", "ነ"),
    (60, "፷", "ስድሳ", "ሥድሳ", "ሠ"),
    (70, "፸", "ሰባ", "ሰብዓ", "ዐ"),
    (80, "፹", "ሰማንያ", "ሰማንያ", "ፈ"),
    (90, "፺", "ዘጠና", "ተስዓ", "ጸ"),
    (100, "፻", "መቶ", "ምዕት", "ቀ"),
    (200, "፪፻", "ሁለት መቶ", "ክልኤቱ ምዕት", "ረ"),
    (300, "፫፻", "ሦስት መቶ", "ሠለስቱ ምዕት", "ሰ"),
    (400, "፬፻", "አራት መቶ", "አርባዕቱ ምዕት", "ተ"),
    (500, "፭፻", "አምስት መቶ", "ሐምስቱ ምዕት", "ኀ"),
    (600, "፮፻", "ስድስት መቶ", "ሥድስቱ ምዕት", "ፀ"),
    (700, "፯፻", "ሰባት መቶ", "ሰብዐቱ ምዕት", "ጰ"),
    (800, "፰፻", "ስምንት መቶ", "ስምንቱ ምዕት", "ፐ")
]

geez_num_data = []
for num, geez_num, amh_txt, geez_txt, char in geez_num_data_raw:
    ab_info = base_abugida_triplets.get(char, {"value": 0, "formula": "", "text": "", "base_name": ""})
    ab_display = f"{ab_info['value']} ({ab_info['base_name']} = {ab_info['text']} = {ab_info['formula']})"
    
    geez_num_data.append({
        "Number - ቁጥር": num,
        "Geez - ግዕዝ Number": geez_num,
        "Amharic - አማርኛ Text": amh_txt,
        "Geez- ግዕዝ Text": geez_txt,
        "ID letter": char,
        "Abugida Base Name Value (አበገደ)": ab_display
    })

geez_num_df = pd.DataFrame(geez_num_data)
st.table(geez_num_df)

# ---------------------------------------------------------------------
# ISOLATED TABLE FOR 182 GE'EZ LETTERS & COMPLETE PRONUNCIATION
# ---------------------------------------------------------------------
st.markdown("---")
st.subheader("🗣️ የ ግእዝ 182ቱ ፊደላት ትርጓሜ/Geez letters Translation ")

geez_pronunciation_matrix = [
    ["አአኮቶ ወእሴብሖ ለእግዚአብሔር", "ሙጻኡ ለቃል", "ለሊሁ ተንሣኢ ወለሊሁ አንሣኢ", "ኣሌፍ ፈጣሬ ኩሉ ዓለም ቀዳማይ ወደኃራዊ", "አምጻኤ ዓለማት", "እግዚአብሔር እግዚእ", "እግዚኦ"],
    ["በትህትናሁ ወረደ ለቤዛ ኩሉ ዓለም", "ጥበቡ ለአብ", "ረቢ ነአምን ብከ", "ባዕድ እምአማ አማልክተ ሐሰት", "ቤት ባዕል እግዚአብሔር", "ብርሃነ ቅዱሳን ፍጹማን", "አልቦ ባእድ አምላክ ዘእንበሌሁ"],
    ["gä (guh)", "gu (goo)", "gi (gee)", "ga (gah)", "ge (gay)", "gə (g/guh)", "go (goh)"],
    ["dä (duh)", "du (doo)", "di (dee)", "da (dah)", "de (day)", "də (d/duh)", "do (doh)"],
    ["hä (huh)", "hu (hoo)", "hi (hee)", "ha (hah)", "he (hay)", "hə (h/huh)", "ho (hoh)"],
    ["wä (wuh)", "wu (woo)", "wi (wee)", "wa (wah)", "we (way)", "wə (w/wuh)", "wo (woh)"],
    ["zä (zuh)", "zu (zoo)", "zi (zee)", "za (zah)", "ze (zay)", "zə (z/zuh)", "zo (zoh)"],
    ["ḥä (huh)", "ḥu (hoo)", "ḥi (hee)", "ḥa (hah)", "ḥe (hay)", "ḥə (h/huh)", "ḥo (hoh)"],
    ["ṭä (tuh)", "ṭu (too)", "ṭi (tee)", "ṭa (tah)", "ṭe (tay)", "ṭə (t/tuh)", "ṭo (toh)"],
    ["yä (yuh)", "yu (yoo)", "yi (yee)", "ya (yah)", "ye (yay)", "yə (y/yuh)", "yo (yoh)"],
    ["kä (kuh)", "ku (koo)", "ki (kee)", "ka (kah)", "ke (kay)", "kə (k/kuh)", "ko (koh)"],
    ["lä (luh)", "lu (loo)", "li (lee)", "la (lah)", "le (lay)", "lə (l/luh)", "lo (loh)"],
    ["mä (muh)", "mu (moo)", "mi (mee)", "ma (mah)", "me (may)", "mə (m/muh)", "mo (moh)"],
    ["nä (nuh)", "nu (noo)", "ni (nee)", "na (nah)", "ne (nay)", "nə (n/nuh)", "no (noh)"],
    ["sä (suh)", "su (soo)", "si (see)", "sa (sah)", "se (say)", "sə (s/suh)", "so (soh)"],
    ["‘ä (uh)", "‘u (oo)", "‘i (ee)", "‘a (ah)", "‘e (ay)", "‘ə (uh)", "‘o (oh)"],
    ["fä (fuh)", "fu (foo)", "fi (fee)", "fa (fah)", "fe (fay)", "fə (f/fuh)", "fo (foh)"],
    ["tsä (tsuh)", "tsu (tsoo)", "tsi (tsee)", "tsa (tsah)", "tse (tsay)", "tsə (ts/tsuh)", "tso (tsoh)"],
    ["qä (q-uh)", "qu (q-oo)", "qi (q-ee)", "qa (q-ah)", "qe (q-ay)", "qə (q/q-uh)", "qo (q-oh)"],
    ["rä (ruh)", "ru (roo)", "ri (ree)", "ra (rah)", "re (ray)", "rə (r/ruh)", "ro (roh)"],
    ["sä (suh)", "su (soo)", "si (see)", "sa (sah)", "se (say)", "sə (s/suh)", "so (soh)"],
    ["tä (tuh)", "tu (too)", "ti (tee)", "ta (tah)", "te (tay)", "tə (t/tuh)", "to (toh)"],
    ["ḫä (kha)", "ḫu (khoo)", "ḫi (khee)", "ḫa (khah)", "ḫe (khay)", "ḫə (kh)", "ḫo (khoh)"],
    ["tsä (tsuh)", "tsu (tsoo)", "tsi (tsee)", "tsa (tsah)", "tse (tsay)", "tsə (ts/tsuh)", "tso (tsoh)"],
    ["p’ä (p'-uh)", "p’u (p'-oo)", "p’i (p'-ee)", "p’a (p'-ah)", "p’e (p'-ay)", "p’ə (p')", "p’o (p'-oh)"],
    ["pä (puh)", "pu (poo)", "pi (pee)", "pa (pah)", "pe (pay)", "pə (p/puh)", "po (poh)"]
]

geez_182_rows = []
for r_idx, row in enumerate(geez_alphabet):
    for c_idx, letter in enumerate(row):
        geez_182_rows.append({
            "182ቱ ፊደላት ": letter,
            "የፊደላቱ ትርጓሜ": geez_pronunciation_matrix[r_idx][c_idx]
        })

geez_182_df = pd.DataFrame(geez_182_rows)
st.dataframe(geez_182_df, use_container_width=True, hide_index=True)
