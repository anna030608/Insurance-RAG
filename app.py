import streamlit as st    
import base64
from pathlib import Path

def get_base64_image(path: str) -> str:
    return base64.b64encode(Path(path).read_bytes()).decode()                                               # Streamlit 기본 모듈 임포트, UI 전체를 이 모듈로 구성함

# =========================
# 0. 가장 먼저 수정할 설정
# =========================
PAGE_TITLE = "얼마나...줄수 있는데요..?"                                      # 브라우저 탭 제목이자 앱 대표 제목, 서비스 이름 바꿀 때 여기만 수정
PAGE_ICON = "💬"                                                          # 브라우저 탭 아이콘, 보험 느낌이면 📄 🩺 💰 등으로 교체 가능
LAYOUT_MODE = "wide"                                                     # 화면 폭 설정, wide가 채팅+사이드바 앱에서 가장 보기 편함
APP_CAPTION = "보험 약관 RAG 챗봇 UI 목업"                                  # 제목 아래 보조 설명 문구
CHAT_PLACEHOLDER = "무엇을 찾고 싶은지 질문하세요."                           # 하단 입력창 회색 placeholder 문구
WELCOME_MESSAGE = "무엇을 찾고 싶은지 질문하세요."                           # 첫 진입 시 assistant가 보여주는 시작 문구

# =========================
# 1. 카드/문구/샘플 데이터
# =========================
SIDEBAR_TITLE = "입력 정보"                                               # 사이드바 섹션 제목, '사고 정보', '계약 정보' 등으로 교체 가능
SUMMARY_CARD_1_TITLE = "보험사"                                           # 상단 요약 카드 1 제목
SUMMARY_CARD_2_TITLE = "가입정보"                                         # 상단 요약 카드 2 제목
SUMMARY_CARD_3_TITLE = "상해유형"                                         # 상단 요약 카드 3 제목

DUMMY_SOURCE_1_PAGE = 23                                                  # UI 목업용 근거 문서 페이지 번호 예시
DUMMY_SOURCE_1_FILE = "KB손해보험_가입상품_약관.pdf"                         # UI 목업용 파일명 예시
DUMMY_SOURCE_2_PAGE = 24                                                  # UI 목업용 두 번째 근거 페이지 번호 예시
DUMMY_SOURCE_2_FILE = "KB손해보험_가입상품_약관.pdf"                         # UI 목업용 두 번째 파일명 예시

# =========================
# 2. 페이지 기본 설정
#    - 공식적으로 페이지 타이틀/아이콘/레이아웃 제어
# =========================
st.set_page_config(                                                       # 페이지 레이아웃, 탭 제목, 아이콘을 초기 렌더 전에 설정
    page_title=PAGE_TITLE,                                                # 브라우저 탭 제목 반영
    page_icon=PAGE_ICON,                                                  # 브라우저 탭 이모지 아이콘 반영
    layout=LAYOUT_MODE,                                                   # wide 또는 centered 선택, 채팅 앱은 보통 wide가 유리
    initial_sidebar_state="expanded",                                     # 사이드바를 처음부터 펼쳐서 보여줌, 입력 위주 앱에 적합
)

# =========================
# 3. CSS 토큰
#    - Streamlit 기본 UI 위에 최소한의 시각 보정만 추가
#    - 색상 자체는 config.toml에서 바꾸고,
#      여백/테두리/모서리/크기는 여기서 바꾸는 구조
# =========================
CARD_RADIUS = "18px"                                                      # 카드 모서리 둥글기, 부드러운 느낌은 16~24px 권장
CARD_PADDING = "14px 16px"                                                # 카드 안쪽 여백, 너무 작으면 답답하고 너무 크면 정보량이 줄어듦
CARD_BORDER = "1px solid rgba(120,120,120,0.18)"                          # 카드 외곽선, 너무 진하면 촌스럽고 너무 약하면 분리감이 약해짐
CARD_GAP = "0.65rem"                                                      # 카드/블록 사이 세로 간격
TITLE_TOP_MARGIN = "0.2rem"                                               # 타이틀 상단 여백
CAPTION_BOTTOM_MARGIN = "0.8rem"                                          # 캡션 아래 여백
CHAT_MAX_WIDTH = "980px"                                                  # 메인 채팅 영역 최대 폭, 너무 넓으면 가독성이 떨어짐
SOURCE_BOX_BG = "rgba(255,255,255,0.45)"                                  # 근거 문서 박스 배경, 테마와 충돌 적은 반투명값
SOURCE_BOX_PADDING = "10px 12px"                                          # 근거 문서 박스 안쪽 여백
SOURCE_BOX_RADIUS = "12px"                                                # 근거 문서 박스 모서리 둥글기
SMALL_TEXT_SIZE = "0.88rem"                                               # 보조 텍스트 크기
CARD_TITLE_SIZE = "0.92rem"                                               # 카드 제목 크기
CARD_VALUE_SIZE = "1.0rem"                                                # 카드 값 크기

CUSTOM_CSS = f"""
<style>
.block-container {{                                                       /* 메인 본문 바깥 컨테이너 여백 보정 */
    padding-top: 1.2rem;                                                  /* 상단 숨막힘 방지 */
    padding-bottom: 1.2rem;                                               /* 하단 여백 확보 */
}}

.main .block-container {{                                                 /* 본문 전체 폭 제어 */
    max-width: {CHAT_MAX_WIDTH};                                          /* 가독성을 위해 본문 폭 제한 */
}}

.app-caption {{                                                           /* 제목 아래 캡션 스타일 */
    margin-top: {TITLE_TOP_MARGIN};                                       /* 제목과 캡션 간 간격 */
    margin-bottom: {CAPTION_BOTTOM_MARGIN};                               /* 캡션 아래 간격 */
    opacity: 0.82;                                                        /* 너무 강조되지 않게 약간 투명도 적용 */
}}

.info-card {{                                                             /* 상단 요약 카드 공통 스타일 */
    border: {CARD_BORDER};                                                /* 카드 경계선 */
    border-radius: {CARD_RADIUS};                                         /* 카드 둥근 모서리 */
    padding: {CARD_PADDING};                                              /* 카드 내부 여백 */
    margin-bottom: {CARD_GAP};                                            /* 카드 하단 간격 */
    background: rgba(255,255,255,0.35);                                   /* 테마를 살리면서 과하지 않게 배경 지정 */
    backdrop-filter: blur(2px);                                           /* 살짝 유리판 느낌, 과한 효과는 아님 */
}}

.info-card-title {{                                                       /* 카드 제목 스타일 */
    font-size: {CARD_TITLE_SIZE};                                         /* 제목 크기 */
    font-weight: 600;                                                     /* 제목 강조 */
    opacity: 0.78;                                                        /* 값보다 덜 강조되게 처리 */
    margin-bottom: 0.3rem;                                                /* 제목과 값 사이 간격 */
}}

.info-card-value {{                                                       /* 카드 값 스타일 */
    font-size: {CARD_VALUE_SIZE};                                         /* 카드 본문 값 크기 */
    line-height: 1.5;                                                     /* 여러 줄일 때 답답하지 않게 줄간격 확보 */
    white-space: pre-wrap;                                                /* 줄바꿈 텍스트 유지 */
    word-break: keep-all;                                                 /* 한글 단어 단위 줄바꿈 우선 */
}}

.mock-source-box {{                                                       /* 근거 문서 박스 스타일 */
    background: {SOURCE_BOX_BG};                                          /* 연한 배경 */
    border: {CARD_BORDER};                                                /* 카드와 통일감 있는 외곽선 */
    border-radius: {SOURCE_BOX_RADIUS};                                   /* 둥근 모서리 */
    padding: {SOURCE_BOX_PADDING};                                        /* 내부 여백 */
    margin-bottom: 0.6rem;                                                /* 박스 사이 간격 */
}}

.small-muted {{                                                           /* 보조 텍스트 스타일 */
    font-size: {SMALL_TEXT_SIZE};                                         /* 작은 글씨 */
    opacity: 0.8;                                                         /* 본문보다 덜 강조 */
}}

.stButton > button {{                                                     /* 기본 버튼 스타일 보정 */
    width: 100%;                                                          /* 사이드바 버튼은 전체폭이 UX상 안정적 */
    border-radius: 12px;                                                  /* 버튼 모서리 둥글기 */
    font-weight: 600;                                                     /* 버튼 라벨 가독성 강화 */
    min-height: 42px;                                                     /* 클릭 영역 확보 */
}}

.stMarkdown, .stMarkdownContainer,
[data-testid="stMarkdownContainer"] {{
    overflow: visible !important;
}}
</style>
"""                                                                          # CSS 문자열 종료

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)                            # 사용자 정의 CSS를 현재 페이지에 주입해 카드/여백 스타일 적용

# =========================
# 4. 세션 상태 초기화
#    - Streamlit은 rerun 구조라 상태를 명시적으로 저장해야 함
# =========================
if "messages" not in st.session_state:                                     # 첫 실행 시에만 messages 키 생성
    st.session_state.messages = [                                          # 채팅 히스토리 기본값 설정
        {
            "role": "assistant",                                           # assistant 역할 메시지로 시작
            "content": WELCOME_MESSAGE,                                    # 첫 시작 안내 문구
            "sources": [],                                                 # 근거 문서 없음
        }
    ]

if "insurer" not in st.session_state:                                      # 보험사 입력 상태가 없으면
    st.session_state.insurer = ""                                          # 빈 문자열로 초기화

if "subscription_info" not in st.session_state:                            # 가입정보 입력 상태가 없으면
    st.session_state.subscription_info = ""                                # 빈 문자열로 초기화

if "injury_type" not in st.session_state:                                  # 상해유형 선택 상태가 없으면
    st.session_state.injury_type = ""                                      # 빈 문자열로 초기화

if "show_sources_default" not in st.session_state:                         # 근거 문서 기본 노출 옵션이 없으면
    st.session_state.show_sources_default = False                          # 기본은 접힌 상태로 시작

# =========================
# 5. 유틸 함수
# =========================
def reset_chat():                                                          # 대화 초기화 버튼이 호출할 함수 정의
    st.session_state.messages = [                                          # 채팅 기록을 최초 상태로 되돌림
        {
            "role": "assistant",                                           # assistant 시작 메시지 복원
            "content": WELCOME_MESSAGE,                                    # 시작 문구 복원
            "sources": [],                                                 # 근거 문서 목록 비움
        }
    ]
    # 아래 3개 입력값은 유지/초기화 중 선택 가능, 현재는 같이 비우도록 설계            # UX 정책 설명
    st.session_state.insurer = ""                                          # 보험사 입력값 초기화
    st.session_state.subscription_info = ""                                # 가입정보 입력값 초기화
    st.session_state.injury_type = ""                                      # 상해유형 선택값 초기화

def render_info_card(title: str, value: str):                              # 상단 요약 카드 1개를 그리는 함수
    safe_value = value if value.strip() else "-"                           # 값이 비어 있으면 대시 표시로 빈칸보다 명확하게 표현
    st.markdown(                                                           # HTML 카드 렌더링 시작
        f"""
        <div class="info-card">                                           
            <div class="info-card-title">{title}</div>                     
            <div class="info-card-value">{safe_value}</div>                
        </div>
        """,
        unsafe_allow_html=True,                                            # HTML/CSS 렌더링 허용
    )

def build_dummy_answer(user_prompt: str) -> tuple[str, list[dict]]:        # UI 목업용 assistant 답변과 근거 문서를 생성하는 함수
    answer = (                                                             # 더미 답변 본문 구성
        f"질문: {user_prompt}\n\n"                                         # 사용자가 입력한 질문을 그대로 보여줘서 응답 흐름 확인
        "현재는 UI/UX 확인용 목업 화면입니다.\n"                              # 아직 백엔드 미연결 상태임을 명시
        "실제 연결 시 이 위치에 약관 검색 결과와 답변이 표시됩니다."            # 추후 실제 답변 자리 안내
    )

    sources = [                                                            # 근거 문서 목업 데이터 시작
        {
            "page": DUMMY_SOURCE_1_PAGE,                                   # 첫 번째 근거 페이지
            "source": DUMMY_SOURCE_1_FILE,                                 # 첫 번째 근거 파일명
            "snippet": "통원 치료와 관련된 보장 기준 예시 문장입니다. 실제 구현 시 검색된 chunk 일부가 여기에 표시됩니다.",  # 근거 문서 일부 텍스트 예시
        },
        {
            "page": DUMMY_SOURCE_2_PAGE,                                   # 두 번째 근거 페이지
            "source": DUMMY_SOURCE_2_FILE,                                 # 두 번째 근거 파일명
            "snippet": "공제금액, 자기부담금, 보상 제외 조건 등 후속 근거 문구가 여기에 표시됩니다.",                     # 두 번째 근거 문장 예시
        },
    ]
    return answer, sources                                                 # answer 문자열과 source 목록을 함께 반환

# =========================
# 6. 상단 헤더
# =========================
logo_b64 = get_base64_image("logo.png")

st.markdown(
    f"""
    <style>
    [data-testid="stMainBlockContainer"] h1::before {{
        content: "";
        display: inline-block;
        width: 48px;
        height: 48px;
        background: url("data:image/png;base64,{logo_b64}") no-repeat center/cover;
        border-radius: 10px;
        vertical-align: middle;
        margin-right: 0.6rem;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

st.title(PAGE_TITLE)
st.markdown(f"<div class='app-caption'>{APP_CAPTION}</div>", unsafe_allow_html=True)
# =========================
# 7. 사이드바
# =========================
with st.sidebar:                                                           # 사이드바 영역 시작
    st.subheader(SIDEBAR_TITLE)                                            # 사이드바 상단 제목 표시

    st.text_input(                                                         # 보험사 자유 입력 필드
        "보험사 입력",                                                      # 사용자에게 보이는 라벨
        key="insurer",                                                     # session_state와 연결되는 키
        placeholder="예: KB손해보험",                                       # 회색 안내 문구
        help="보험사명을 넣으면 상단 요약 카드에 즉시 반영됩니다.",             # 입력란 오른쪽 도움말
    )

    st.text_area(                                                          # 가입정보 입력 필드
        "가입정보 입력",                                                    # 사용자에게 보이는 라벨
        key="subscription_info",                                           # session_state 키
        placeholder="예: 실손의료비, 2024년 가입, 통원 특약 포함",              # 예시 문구
        height=110,                                                        # 너무 작지 않게 높이 확보
        help="가입상품, 가입시기, 특약 등을 자유롭게 적습니다.",                # 도움말
    )

    st.selectbox(                                                          # 상해유형 선택 필드
        "상해유형 입력",                                                    # 사용자에게 보이는 라벨
        options=["", "통원", "입원", "골절", "화상", "교통사고", "질병", "기타"],  # MVP에서 충분한 수준의 선택지
        key="injury_type",                                                 # session_state 키
        help="명확한 값이 있으면 선택하고, 없으면 비워둡니다.",                 # 도움말
    )

    st.checkbox(                                                           # 근거 문서 기본 노출 옵션
        "근거 문서 기본 펼침",                                               # 체크박스 라벨
        key="show_sources_default",                                        # session_state에 자동 저장
        help="답변 아래 근거 문서 expander를 기본적으로 열어둘지 결정합니다.",   # UX 옵션 설명
    )

    st.button(                                                             # 대화 초기화 버튼
        "대화 초기화",                                                      # 버튼 라벨
        on_click=reset_chat,                                               # 클릭 시 실행할 함수
        use_container_width=True,                                          # 사이드바 전체폭 사용
        type="primary",                                                    # 메인 액션 버튼으로 강조
    )

    st.divider()                                                           # 사이드바 구분선 추가
    st.caption("현재는 UI 목업만 확인하는 단계입니다.")                         # 상태 안내 문구
    st.caption("백엔드 연결 전 레이아웃·문구·색상만 먼저 검토합니다.")           # 현재 범위 설명

# =========================
# 8. 상단 요약 카드
# =========================
col1, col2, col3 = st.columns(3)                                           # 3열 레이아웃 생성

with col1:                                                                 # 첫 번째 카드 컬럼
    render_info_card(SUMMARY_CARD_1_TITLE, st.session_state.insurer)       # 보험사 카드 렌더링

with col2:                                                                 # 두 번째 카드 컬럼
    render_info_card(SUMMARY_CARD_2_TITLE, st.session_state.subscription_info)  # 가입정보 카드 렌더링

with col3:                                                                 # 세 번째 카드 컬럼
    render_info_card(SUMMARY_CARD_3_TITLE, st.session_state.injury_type)   # 상해유형 카드 렌더링

st.divider()                                                               # 카드 영역과 채팅 영역을 분리하는 구분선

# =========================
# 9. 채팅 이력 표시
# =========================
for msg in st.session_state.messages:                                       # 저장된 전체 메시지를 순서대로 반복
    with st.chat_message(msg["role"]):                                     # 각 메시지를 user 또는 assistant 말풍선으로 렌더링
        st.write(msg["content"])                                           # 메시지 본문 텍스트 출력

        if msg["role"] == "assistant" and msg.get("sources"):              # assistant 메시지이며 근거 문서가 있을 때만
            with st.expander(                                              # 접고 펼칠 수 있는 근거 문서 영역 생성
                "근거 문서 펼치기",                                         # expander 제목
                expanded=st.session_state.show_sources_default,             # 체크박스 옵션에 따라 기본 열림 여부 제어
            ):
                for i, src in enumerate(msg["sources"], start=1):          # 근거 문서 리스트를 번호와 함께 출력
                    st.markdown(                                           # 가벼운 HTML 박스로 근거 문서 표시
                        f"""
                        <div class="mock-source-box">
                            <div><strong>[{i}] page:</strong> {src['page']}</div>
                            <div><strong>source:</strong> {src['source']}</div>
                            <div class="small-muted" style="margin-top:0.4rem;">{src['snippet']}</div>
                        </div>
                        """,
                        unsafe_allow_html=True,                             # HTML 스타일 적용 허용
                    )

# =========================
# 10. 하단 채팅 입력
#     - placeholder는 회색으로 보였다가 클릭 시 사라짐
# =========================
prompt = st.chat_input(CHAT_PLACEHOLDER)                                   # 하단 고정형 채팅 입력 위젯 생성

if prompt:                                                                 # 사용자가 질문을 입력한 경우에만 아래 로직 실행
    st.session_state.messages.append(                                      # user 메시지를 히스토리에 먼저 저장
        {
            "role": "user",                                                # 사용자 역할 메시지
            "content": prompt,                                             # 입력한 질문 본문
            "sources": [],                                                 # user 메시지에는 근거 문서 없음
        }
    )

    answer, sources = build_dummy_answer(prompt)                           # 현재는 목업용 answer/sources를 생성

    st.session_state.messages.append(                                      # assistant 메시지도 히스토리에 저장
        {
            "role": "assistant",                                           # assistant 역할 메시지
            "content": answer,                                             # 더미 답변 본문
            "sources": sources,                                            # 더미 근거 문서 목록
        }
    )

    st.rerun()                                                             # 방금 저장한 user/assistant 메시지를 즉시 전체 화면에 반영하기 위해 재실행