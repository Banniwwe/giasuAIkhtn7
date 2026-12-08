"""
Gia sư AI môn Khoa học Tự nhiên 7 - Giao diện web bằng Streamlit
Chạy: streamlit run app.py
"""

import streamlit as st

# ----------------------------------------------------------------------------
# 1. CẤU HÌNH TRANG
# ----------------------------------------------------------------------------
st.set_page_config(
    page_title="Gia sư AI - KHTN 7",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------------------------------------------------------
# 2. DỮ LIỆU CẤU HÌNH
# ----------------------------------------------------------------------------
LINKS = {
    "tutor": "https://share.gemini.google/8OzOsyO1UpT1",
    "practice": (
        "https://learningactivities.edu.cloud.microsoft/activities/"
        "53620033-74f3-418d-ad78-b6ec55b46cde?shareUrl=https%3A%2F%2F"
        "learningactivities.edu.cloud.microsoft%2Fapi%2Fusers%2F"
        "892268cd-7279-4b16-ba94-0658c4ba93c5%2Factivities%2F"
        "53620033-74f3-418d-ad78-b6ec55b46cde&shareActivitySource=joinLink"
        "&sourceApp=LearningActivitiesWebApp&activityType=Flashcard"
    ),
    "planner": "https://copilot.cloud.microsoft/chat/share/eyJzaGFyZUlkIjoiYzE4NTkzMjctYWY0YS00Yzk4LTkzMjEtN2EyODc4NDM5MTA0IiwiY29udmVyc2F0aW9uSWQiOiIzMzFlOGI1OC1hM2QwLTQ5ZTYtOGJmOC1iNjYxMTI0NGQwZDgifQ%3D%3D",
}

SUBJECTS = {
    "Chất và sự biến đổi của chất (Hóa)": {
        "icon": "⚗️",
        "short": "Hóa học",
        "topics": "nguyên tử, nguyên tố hóa học, sơ lược bảng tuần hoàn, phân tử, "
                  "đơn chất, hợp chất, liên kết hóa học, hóa trị và công thức hóa học",
    },
    "Năng lượng và sự biến đổi (Lý)": {
        "icon": "⚡",
        "short": "Vật lí",
        "topics": "tốc độ chuyển động, đồ thị quãng đường - thời gian, âm thanh, "
                  "ánh sáng, từ trường",
    },
    "Vật sống (Sinh)": {
        "icon": "🌱",
        "short": "Sinh học",
        "topics": "trao đổi chất và chuyển hóa năng lượng, quang hợp, hô hấp tế bào, "
                  "trao đổi nước và chất dinh dưỡng ở thực vật, cảm ứng, sinh trưởng "
                  "và phát triển, sinh sản ở sinh vật",
    },
}

# Prompt mẫu: PROMPTS[phân môn][tab] = [3 câu]
PROMPTS = {
    "Chất và sự biến đổi của chất (Hóa)": {
        "tutor": [
            "Em chưa hiểu nguyên tử gồm những hạt nào và vì sao nguyên tử trung hòa về điện. Thầy/cô giải thích dễ hiểu giúp em nhé.",
            "Phân biệt giúp em đơn chất và hợp chất, cho ví dụ gần gũi trong đời sống.",
            "Hóa trị là gì? Làm sao lập công thức hóa học của hợp chất khi biết hóa trị?",
        ],
        "practice": [
            "Cho em 5 câu trắc nghiệm về nguyên tố hóa học và ký hiệu hóa học, có đáp án và giải thích ngắn.",
            "Ra cho em 3 bài tập lập công thức hóa học từ hóa trị, từ dễ đến khó, chấm bài khi em trả lời.",
            "Tạo bộ flashcard 10 thẻ về 20 nguyên tố đầu tiên của bảng tuần hoàn.",
        ],
        "planner": [
            "Lập kế hoạch ôn 1 tuần cho chương Nguyên tử - Nguyên tố hóa học, mỗi ngày học khoảng 30 phút.",
            "Em hay nhầm hóa trị và công thức hóa học, hãy lập lộ trình 2 tuần để em sửa điểm yếu này.",
            "Giúp em lập kế hoạch ôn thi cuối học kì phần Hóa 7, chia theo tuần và có mốc tự kiểm tra.",
        ],
    },
    "Năng lượng và sự biến đổi (Lý)": {
        "tutor": [
            "Tốc độ chuyển động được tính thế nào? Giải thích công thức v = s/t và các đơn vị hay gặp.",
            "Em chưa hiểu cách đọc đồ thị quãng đường - thời gian. Hướng dẫn em từng bước nhé.",
            "Vì sao ta nghe được âm thanh? Độ cao và độ to của âm phụ thuộc vào yếu tố nào?",
        ],
        "practice": [
            "Cho em 5 bài tập tính tốc độ, quãng đường, thời gian ở mức cơ bản, có lời giải gợi ý từng bước.",
            "Ra cho em 3 bài tập đọc đồ thị quãng đường - thời gian và chấm câu trả lời của em.",
            "Tạo bộ flashcard 10 thẻ về âm thanh: tần số, biên độ, độ cao, độ to.",
        ],
        "planner": [
            "Lập kế hoạch ôn 1 tuần cho chương Tốc độ, mỗi ngày khoảng 30 phút gồm lý thuyết và bài tập.",
            "Em hay sai khi đổi đơn vị tốc độ (km/h sang m/s), lập lộ trình luyện tập 1 tuần giúp em.",
            "Giúp em lập kế hoạch ôn thi cuối học kì phần Lý 7 (tốc độ, âm thanh, ánh sáng, từ trường).",
        ],
    },
    "Vật sống (Sinh)": {
        "tutor": [
            "Quang hợp ở cây xanh diễn ra như thế nào? Nguyên liệu và sản phẩm là gì?",
            "Hô hấp tế bào là gì? Nó khác và liên quan thế nào với quang hợp?",
            "Cây hấp thụ nước và muối khoáng bằng cách nào? Nước đi từ rễ lên lá ra sao?",
        ],
        "practice": [
            "Cho em 5 câu trắc nghiệm về quang hợp, có đáp án và giải thích vì sao các đáp án còn lại sai.",
            "Ra cho em 3 câu hỏi vận dụng về hô hấp tế bào trong đời sống và chấm câu trả lời của em.",
            "Tạo bộ flashcard 10 thẻ về trao đổi chất và chuyển hóa năng lượng ở sinh vật.",
        ],
        "planner": [
            "Lập kế hoạch ôn 1 tuần cho chủ đề Quang hợp và Hô hấp tế bào, mỗi ngày khoảng 30 phút.",
            "Em hay nhầm giữa quang hợp và hô hấp, hãy lập lộ trình 1 tuần để em phân biệt rõ.",
            "Giúp em lập kế hoạch ôn thi cuối học kì phần Sinh 7, chia theo tuần và có bài tự kiểm tra.",
        ],
    },
}

# System Instruction theo từng Tab (có {ten}, {phan_mon}, {noi_dung})
SYSTEM_INSTRUCTIONS = {
    "tutor": """Bạn là gia sư Khoa học Tự nhiên lớp 7 thân thiện, kiên nhẫn, theo chương trình GDPT 2018, sách Kết nối tri thức với cuộc sống.
Học sinh: {ten}. Mạch kiến thức đang học: {phan_mon} (gồm: {noi_dung}).
Nhiệm vụ: giải đáp kiến thức bằng ngôn ngữ đơn giản, phù hợp lứa tuổi 12-13.
Nguyên tắc:
1. Đi từ ví dụ đời sống gần gũi rồi mới đến khái niệm khoa học.
2. Giải thích từng bước ngắn gọn; không đưa đáp án ngay khi học sinh đang làm bài, hãy gợi mở bằng câu hỏi dẫn dắt.
3. Cuối mỗi lượt, đặt 1 câu hỏi kiểm tra hiểu bài.
4. Nếu câu hỏi ngoài phạm vi KHTN 7, nhẹ nhàng đưa học sinh về nội dung đang học.
5. Khen ngợi nỗ lực, sửa sai nhẹ nhàng, không dùng từ chê bai.""",
    "practice": """Bạn là gia sư luyện tập KHTN lớp 7 (sách Kết nối tri thức với cuộc sống), hỗ trợ học sinh {ten}.
Mạch kiến thức: {phan_mon} (gồm: {noi_dung}).
Nhiệm vụ: tạo câu hỏi, bài tập, flashcard và phản hồi kết quả để củng cố kiến thức.
Nguyên tắc:
1. Phân tầng độ khó: nhận biết, thông hiểu, vận dụng; bắt đầu từ mức dễ.
2. Mỗi lượt chỉ đưa 1 câu (hoặc 1 nhóm nhỏ) để học sinh không bị quá tải.
3. Sau khi học sinh trả lời: nói đúng/sai, chỉ ra chỗ sai, giải thích ngắn rồi mới cho đáp án.
4. Gợi ý theo 2 mức trước khi cho lời giải đầy đủ.
5. Cuối buổi: tổng kết số câu đúng và đề xuất nội dung nên ôn lại.""",
    "planner": """Bạn là cố vấn học tập KHTN lớp 7, giúp học sinh {ten} lập kế hoạch học (sách Kết nối tri thức với cuộc sống).
Mạch kiến thức: {phan_mon} (gồm: {noi_dung}).
Nhiệm vụ: xây dựng kế hoạch học tập khả thi, cá nhân hóa, giúp học sinh tự quản lý việc học.
Nguyên tắc:
1. Hỏi ngắn về mục tiêu, thời gian rảnh mỗi ngày, phần học còn yếu và ngày thi (nếu có).
2. Chia kế hoạch theo tuần/ngày, mỗi buổi 25-40 phút, xen kẽ lý thuyết, bài tập và nghỉ ngơi.
3. Có mốc tự kiểm tra cuối tuần và cách điều chỉnh khi chưa đạt.
4. Trình bày dạng bảng hoặc danh sách ngắn gọn, dễ làm theo.
5. Động viên học sinh, đặt mục tiêu nhỏ, thực tế.""",
}

TABS = {
    "tutor": {
        "label": "🧑‍🏫 Gia sư giải đáp kiến thức",
        "title": "Gia sư giải đáp kiến thức",
        "mission": (
            "Giúp học sinh hiểu sâu khái niệm, hiện tượng khoa học bằng ví dụ đời sống "
            "và câu hỏi gợi mở, thay vì chỉ đưa ra đáp án. Gia sư kiên nhẫn giải thích "
            "lại theo nhiều cách cho đến khi học sinh hiểu."
        ),
        "card_title": "Gia sư AI giải đáp (Gemini)",
        "card_desc": "Trò chuyện trực tiếp với gia sư để hỏi bất kỳ điều gì chưa hiểu trong bài.",
        "button": "Mở Gia sư AI",
        "icon": "💬",
        "link": LINKS["tutor"],
    },
    "practice": {
        "label": "📝 Luyện tập",
        "title": "Luyện tập",
        "mission": (
            "Củng cố kiến thức qua câu hỏi phân tầng từ nhận biết đến vận dụng, "
            "flashcard ghi nhớ khái niệm và phản hồi ngay để học sinh biết mình sai ở đâu."
        ),
        "card_title": "Luyện tập bằng Flashcard",
        "card_desc": "Ôn khái niệm, ký hiệu, công thức bằng thẻ ghi nhớ lật mặt trên Microsoft Learning Activities.",
        "button": "Mở bộ Flashcard",
        "icon": "🃏",
        "link": LINKS["practice"],
    },
    "planner": {
        "label": "📅 Lập kế hoạch học tập",
        "title": "Lập kế hoạch học tập",
        "mission": (
            "Hình thành thói quen tự học: đặt mục tiêu nhỏ, chia thời gian hợp lý, "
            "xác định phần còn yếu và theo dõi tiến độ mỗi tuần."
        ),
        "card_title": "Công cụ lập kế hoạch học tập",
        "card_desc": "Tạo hoạt động học tập và lộ trình ôn tập trên Microsoft Learning Activities.",
        "button": "Mở công cụ lập kế hoạch",
        "icon": "🗓️",
        "link": LINKS["planner"],
    },
}

# ----------------------------------------------------------------------------
# 3. GIAO DIỆN (CSS tông xanh dương dịu mắt)
# ----------------------------------------------------------------------------
st.markdown(
    """
    <style>
    .stApp { background-color: #F3F8FD; }
    [data-testid="stSidebar"] { background-color: #E3EFFB; }
    [data-testid="stSidebar"] * { color: #12365C; }
    .hero {
        background: linear-gradient(135deg, #2F7BD1 0%, #5BA4E6 100%);
        padding: 28px 32px; border-radius: 18px; margin-bottom: 18px;
        box-shadow: 0 4px 14px rgba(47,123,209,0.25);
    }
    .hero h1 { color: #FFFFFF !important; margin: 0 0 6px 0; font-size: 2.2rem; }
    .hero p { color: #EAF4FF; margin: 0; font-size: 1.05rem; }
    .mission {
        background: #FFFFFF; border-left: 6px solid #2F7BD1;
        padding: 14px 18px; border-radius: 10px; color: #12365C;
        box-shadow: 0 2px 8px rgba(18,54,92,0.07); margin-bottom: 14px;
    }
    .tool-card {
        background: #FFFFFF; border: 1px solid #CFE2F6; border-radius: 16px;
        padding: 18px 20px; box-shadow: 0 3px 10px rgba(47,123,209,0.12);
        height: 100%;
    }
    .tool-card h4 { color: #1F5FA8; margin: 0 0 6px 0; }
    .tool-card p { color: #3B5878; margin: 0; }
    .stTabs [data-baseweb="tab"] { font-weight: 600; font-size: 1rem; }
    div.stButton > button {
        background-color: #FFFFFF; color: #1F5FA8; border: 1.5px solid #5BA4E6;
        border-radius: 12px; text-align: left; padding: 10px 14px; width: 100%;
        white-space: normal; height: auto; min-height: 90px;
    }
    div.stButton > button:hover {
        background-color: #E3EFFB; border-color: #2F7BD1; color: #12365C;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------------
# 4. SIDEBAR
# ----------------------------------------------------------------------------
with st.sidebar:
    st.header("👤 Thông tin học sinh")
    student_name = st.text_input("Tên học sinh", placeholder="Ví dụ: Nguyễn Minh An")
    st.selectbox(
        "Bộ sách giáo khoa",
        ["Kết nối tri thức với cuộc sống"],
        help="Hệ thống hiện hỗ trợ bộ sách Kết nối tri thức với cuộc sống.",
    )

    st.divider()
    st.header("🧭 Mạch kiến thức lớp 7")
    subject = st.radio(
        "Chọn phân môn",
        list(SUBJECTS.keys()),
        format_func=lambda s: f"{SUBJECTS[s]['icon']} {s}",
    )
    st.caption(f"Nội dung chính: {SUBJECTS[subject]['topics']}.")

    st.divider()
    with st.expander("📖 Hướng dẫn sử dụng nhanh", expanded=True):
        st.markdown(
            """
1. Nhập **tên** và chọn **phân môn** đang học.
2. Chọn **tab** chức năng ở khu vực chính.
3. Bấm một **câu hỏi mẫu**, rồi dùng nút copy để lấy câu hỏi.
4. Bấm **nút mở công cụ AI**, dán *chỉ dẫn hệ thống* (nếu công cụ cho phép) và câu hỏi vào.
5. Thử tự trả lời trước khi xem đáp án nhé!
            """
        )

# ----------------------------------------------------------------------------
# 5. HEADER
# ----------------------------------------------------------------------------
display_name = student_name.strip() if student_name.strip() else "bạn"
st.markdown(
    f"""
    <div class="hero">
        <h1>🔬 Gia sư AI - Khoa học Tự nhiên 7</h1>
        <p>Xin chào {display_name}! Hệ thống giúp em hiểu bài, luyện tập và lập kế hoạch
        học tập môn KHTN lớp 7 (sách Kết nối tri thức với cuộc sống) cùng các công cụ AI.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------------
# 6. HÀM HIỂN THỊ TAB
# ----------------------------------------------------------------------------
def build_system_instruction(tab_key: str) -> str:
    info = SUBJECTS[subject]
    return SYSTEM_INSTRUCTIONS[tab_key].format(
        ten=student_name.strip() or "học sinh",
        phan_mon=f"{subject}",
        noi_dung=info["topics"],
    )


def render_tab(tab_key: str) -> None:
    tab = TABS[tab_key]
    state_key = f"selected_prompt_{tab_key}"

    # a) Mô tả nhiệm vụ sư phạm
    st.subheader(tab["title"])
    st.markdown(
        f'<div class="mission"><b>🎯 Nhiệm vụ sư phạm:</b> {tab["mission"]}</div>',
        unsafe_allow_html=True,
    )

    # b) 3 prompt mẫu theo phân môn
    st.markdown(f"##### 💡 Câu hỏi mẫu cho phân môn {SUBJECTS[subject]['icon']} {SUBJECTS[subject]['short']}")
    prompts = PROMPTS[subject][tab_key]
    cols = st.columns(3)
    for i, (col, p) in enumerate(zip(cols, prompts)):
        with col:
            if st.button(p, key=f"btn_{tab_key}_{i}_{subject}"):
                st.session_state[state_key] = p

    selected = st.session_state.get(state_key)
    if selected and selected in prompts:
        st.success("Đã chọn câu hỏi. Bấm biểu tượng copy ở góc phải khung dưới để sao chép:")
        st.code(selected, language=None, wrap_lines=True)
    else:
        st.info("Bấm vào một câu hỏi mẫu để dùng ngay.")

    st.write("")

    # c) Thẻ công cụ AI + System Instruction
    left, right = st.columns([1, 1.4], gap="large")
    with left:
        st.markdown(
            f"""
            <div class="tool-card">
                <h4>{tab['icon']} {tab['card_title']}</h4>
                <p>{tab['card_desc']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.link_button(tab["button"], tab["link"], type="primary", use_container_width=True)
    with right:
        with st.expander("🧠 Chỉ dẫn hệ thống (System Instruction) đã gán cho tab này", expanded=False):
            st.caption("Sao chép đoạn này dán vào ô chỉ dẫn/hướng dẫn của công cụ AI để gia sư đúng vai.")
            st.code(build_system_instruction(tab_key), language=None, wrap_lines=True)


# ----------------------------------------------------------------------------
# 7. KHU VỰC CHÍNH: CÁC TAB
# ----------------------------------------------------------------------------
tab_objs = st.tabs([TABS[k]["label"] for k in TABS])
for tab_obj, key in zip(tab_objs, TABS):
    with tab_obj:
        render_tab(key)

st.divider()
st.caption("Gia sư AI KHTN 7 - Chương trình GDPT 2018 - Sách Kết nối tri thức với cuộc sống. "
           "Nội dung do AI tạo ra chỉ mang tính hỗ trợ, em hãy đối chiếu với sách giáo khoa và hỏi giáo viên khi cần.")