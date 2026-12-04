"""
동행 (Đồng Hành) — 베트남 유학생을 위한 AI 생활·체류 도우미 대시보드
실행: streamlit run app.py
"""
from __future__ import annotations

import json
import warnings
from datetime import date, timedelta

# altair 5.4 + narwhals 최신 버전 조합에서 나오는 무해한 경고 숨기기
warnings.filterwarnings("ignore", message=".*narwhals.*")
warnings.filterwarnings("ignore", category=UserWarning, module="altair")

import altair as alt
import pandas as pd
import streamlit as st

from ai_engine import (MIN_SCORE, Retriever, detect_lang, gemini_answer, is_emergency,
                       template_answer, work_rule)
from dashboard_logic import (DAYS, build_checklist, min_wage_for, minus_months, status_label, today_kst,
                             weekly_hours_summary)
from knowledge_base import (CHECKED, DOCS, STATS_NATIONALITY_2025_07, STATS_SOURCES, STATS_TOTAL,
                            STATS_VISA_2025_07, VN_SHARE)

BLUE = "#257de0"
GRAY = "#b4b4b4"
RED = "#ec4646"


def vdata(df: pd.DataFrame) -> alt.Data:
    """DataFrame을 JSON 값으로 넘겨서 altair의 DataFrame 변환(경고 발생 지점)을 거치지 않게 한다."""
    return alt.Data(values=json.loads(df.to_json(orient="records", force_ascii=False)))

st.set_page_config(page_title="동행 · 베트남 유학생 AI 도우미", page_icon="🤝", layout="wide")


# ---------------------------------------------------------------------------
# 공통 리소스
# ---------------------------------------------------------------------------
@st.cache_resource
def get_retriever() -> Retriever:
    return Retriever(DOCS)


@st.cache_data
def get_eval():
    return get_retriever().evaluate()


def get_secret(name: str, default: str = "") -> str:
    try:
        return st.secrets.get(name, default)
    except Exception:
        return default


retriever = get_retriever()
API_KEY = get_secret("GEMINI_API_KEY")
MODEL = get_secret("GEMINI_MODEL", "gemini-2.5-flash")
TODAY = today_kst()

if "chat" not in st.session_state:
    st.session_state.chat = []          # [{"role","content","sources","lang","category"}]
if "done" not in st.session_state:
    st.session_state.done = {}
if "hours" not in st.session_state:
    st.session_state.hours = pd.DataFrame({"요일": DAYS, "시간": [4, 0, 4, 0, 4, 8, 0]})

# ---------------------------------------------------------------------------
# 사이드바: 내 프로필
# ---------------------------------------------------------------------------
with st.sidebar:
    st.header("👤 내 프로필")
    st.caption("입력한 정보는 이 브라우저 세션에서만 쓰이고 저장되지 않아요. 여권번호 같은 개인정보는 넣지 마세요.")
    nickname = st.text_input("닉네임 (선택)", value="Minh")
    visa = st.radio("체류 자격", ["D-2", "D-4"], horizontal=True,
                    help="D-2: 학위과정 유학 / D-4: 어학연수(어학당)")
    if visa == "D-2":
        course = st.selectbox("과정", ["전문학사", "학사 1~2학년", "학사 3~4학년", "석사·박사"], index=1)
    else:
        course = "어학연수"
        st.selectbox("과정", ["어학연수"], disabled=True)
    topik = st.select_slider("TOPIK 등급", options=[0, 1, 2, 3, 4, 5, 6], value=3,
                             format_func=lambda x: "없음" if x == 0 else f"{x}급")
    bonus = st.checkbox("우대요건 해당 (인증대학 재학 · 성적 우수 · 한국어 우수 중 하나)", value=False)
    attendance_ok = True
    if visa == "D-4":
        attendance_ok = st.checkbox("완료한 학기 평균 출석률 90% 이상", value=True)

    st.divider()
    entry = st.date_input("입국일", value=TODAY - timedelta(days=240))
    has_arc = st.checkbox("외국인등록 완료", value=True)
    arc_date = st.date_input("외국인등록일", value=entry + timedelta(days=30)) if has_arc else None
    expiry = st.date_input("체류기간 만료일", value=TODAY + timedelta(days=100))

    st.divider()
    if API_KEY:
        st.success(f"🧠 생성형 AI 연결됨 ({MODEL})")
    else:
        st.info("🔎 문서 검색 AI 모드\n\n`GEMINI_API_KEY`를 Secrets에 넣으면 생성형 AI 답변이 켜져요.")

rule = work_rule(visa, course, topik, bonus, entry, TODAY, attendance_ok)
profile_text = (f"체류자격 {visa}, 과정 {course}, TOPIK {topik if topik else '없음'}, 우대요건 {'있음' if bonus else '없음'}, "
                f"입국일 {entry}, 체류기간 만료일 {expiry}, 오늘 {TODAY}")

# ---------------------------------------------------------------------------
# 헤더
# ---------------------------------------------------------------------------
st.title("🤝 동행 · Đồng Hành")
st.markdown("**한국에 사는 베트남 유학생을 위한 AI 생활·체류 도우미** — 내 비자에 맞춘 할 일, 아르바이트 허용 시간, "
            "출처가 있는 AI 상담을 한 화면에서.  \n"
            "*Trợ lý AI cho du học sinh Việt Nam tại Hàn Quốc — hỏi bằng tiếng Việt hoặc tiếng Hàn đều được.*")

tab_dash, tab_chat, tab_stats, tab_about = st.tabs(["📊 내 대시보드", "💬 AI 상담", "📈 유학생 통계", "ℹ️ 서비스 소개"])

# ---------------------------------------------------------------------------
# 탭 1: 대시보드
# ---------------------------------------------------------------------------
with tab_dash:
    st.subheader(f"{nickname or '나'}님의 체류 현황 · 오늘 {TODAY:%Y-%m-%d}")

    d_left = (expiry - TODAY).days
    ext_start = minus_months(expiry, 4)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("체류기간 만료까지", f"D-{d_left}" if d_left >= 0 else f"D+{-d_left}", help=f"만료일 {expiry}")
    c2.metric("연장 신청 시작일", f"{ext_start:%Y-%m-%d}", help="만료 4개월 전부터 신청할 수 있어요.")
    if rule.allowed:
        c3.metric("주당 허용 알바 시간", f"{rule.weekday_cap}시간",
                  "주말·방학 무제한" if rule.weekend_unlimited else "주말 포함 상한", delta_color="off")
    else:
        c3.metric("주당 허용 알바 시간", "신청 불가", delta_color="off")
    c4.metric("내 TOPIK / 기준", f"{topik}급 / {rule.topik_required}급" if topik else f"없음 / {rule.topik_required}급",
              "기준 충족" if rule.meets_language else "기준 미충족",
              delta_color="normal" if rule.meets_language else "inverse")

    if d_left < 0:
        st.error("⚠️ 체류기간이 지났어요. 바로 관할 출입국·외국인청 또는 ☎1345에 연락하세요.")
    elif TODAY >= ext_start:
        st.warning(f"🔔 지금 체류기간 연장 신청이 가능해요. 만료일({expiry})까지 {d_left}일 남았어요 → 하이코리아에서 신청")
    else:
        st.success(f"체류기간은 여유가 있어요. 연장 신청은 {ext_start}부터 가능해요.")

    st.caption(f"📌 {rule.note}")

    left, right = st.columns([1.15, 1])

    with left:
        st.markdown("#### ✅ 내 할 일 체크리스트")
        st.caption("프로필로 자동 계산한 기한이에요. 끝낸 일은 '완료'에 체크하세요.")
        df = build_checklist(visa, entry, arc_date, expiry, TODAY, {})
        with st.container(border=True):
            h = st.columns([0.09, 0.5, 0.2, 0.21])
            for col, name in zip(h, ["완료", "할 일", "기한", "상태"]):
                col.markdown(f"**{name}**")
            for _, row in df.iterrows():
                cols = st.columns([0.09, 0.5, 0.2, 0.21], vertical_alignment="center")
                default = bool(row["완료"])
                is_done = cols[0].checkbox(row["할 일"], value=default, key=f"done_{visa}_{row['key']}",
                                           label_visibility="collapsed")
                cols[1].markdown(f"{row['할 일']}  \n<span style='color:gray;font-size:0.8em'>{row['분류']}</span>",
                                 unsafe_allow_html=True)
                cols[2].markdown(row["기한"])
                cols[3].markdown(status_label(row["due"], TODAY, is_done, row["kind"]))

    with right:
        st.markdown("#### ⏱️ 이번 주 아르바이트 시간")
        if not rule.allowed:
            st.info("지금은 시간제취업 허가를 받을 수 없는 상태예요. 위 안내를 확인하세요.")
        else:
            hours = st.data_editor(
                st.session_state.hours,
                hide_index=True,
                disabled=["요일"],
                column_config={"시간": st.column_config.NumberColumn("근무 시간", min_value=0, max_value=24, step=0.5)},
                key="hours_editor",
                use_container_width=True,
                height=290,
            )
            summ = weekly_hours_summary(hours, rule.weekday_cap, rule.weekend_unlimited)
            scope = "주중(월~금)" if rule.weekend_unlimited else "주말 포함 전체"
            st.progress(min(summ["ratio"], 1.0),
                        text=f"{scope} {summ['counted']:g} / {rule.weekday_cap}시간")
            if summ["over"]:
                st.error(f"⚠️ 상한을 {-summ['remaining']:g}시간 넘었어요. 무허가 초과 근무는 처벌 대상이 될 수 있어요.")
            else:
                st.success(f"이번 주 {summ['remaining']:g}시간 더 일할 수 있어요.")
            wage = min_wage_for(TODAY)
            st.caption(f"💰 최저임금({TODAY.year}년 시급 {wage:,}원) 기준 예상 세전 금액: "
                       f"**{int(summ['total'] * wage):,}원** (주휴수당 제외)")

            chart_df = hours.copy()
            chart_df["시간"] = pd.to_numeric(chart_df["시간"], errors="coerce").fillna(0)
            chart_df["kind"] = ["주중"] * 5 + ["주말"] * 2
            bars = alt.Chart(vdata(chart_df)).mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4, color=BLUE).encode(
                x=alt.X("요일:N", sort=DAYS, title=None, axis=alt.Axis(labelAngle=0)),
                y=alt.Y("시간:Q", title="시간"),
                opacity=alt.condition(alt.datum.kind == "주말", alt.value(0.55), alt.value(1.0)),
                tooltip=["요일:N", "시간:Q", alt.Tooltip("kind:N", title="구분")],
            ).properties(height=180)
            st.altair_chart(bars, use_container_width=True)

# ---------------------------------------------------------------------------
# 탭 2: AI 상담
# ---------------------------------------------------------------------------
with tab_chat:
    mode = f"생성형 AI({MODEL}) + 문서 검색(RAG)" if API_KEY else "문서 검색 AI (TF-IDF · 코사인 유사도)"
    st.subheader("💬 AI 상담 — 출처가 있는 답변")
    st.caption(f"모드: {mode} · 지식 베이스 {len(DOCS)}개 문서 · 마지막 확인 {CHECKED}. "
               "AI는 문서에 있는 내용만 답하고, 근거 문서를 함께 보여 줘요.")

    examples = [
        "학부 2학년인데 TOPIK 3급이면 알바 몇 시간 가능해요?",
        "Visa sắp hết hạn, khi nào thì gia hạn được?",
        "배달 아르바이트 해도 되나요?",
        "Bảo hiểm y tế mỗi tháng đóng bao nhiêu?",
    ]
    ex_cols = st.columns(len(examples))
    clicked = None
    for col, ex in zip(ex_cols, examples):
        if col.button(ex, use_container_width=True):
            clicked = ex

    for msg in st.session_state.chat:
        with st.chat_message(msg["role"], avatar="🤝" if msg["role"] == "assistant" else "🙋"):
            st.markdown(msg["content"])
            if msg.get("sources"):
                with st.expander("📚 근거 문서와 검색 점수"):
                    for s in msg["sources"]:
                        st.markdown(f"- **{s['title']}** — 유사도 {s['score']:.2f}  \n  출처: [{s['source']}]({s['url']})")

    query = st.chat_input("질문을 입력하세요 (한국어 / Tiếng Việt)") or clicked
    if query:
        lang = detect_lang(query)
        st.session_state.chat.append({"role": "user", "content": query})
        with st.chat_message("user", avatar="🙋"):
            st.markdown(query)

        results = retriever.search(query, k=3)
        best, best_score = results[0]
        parts = []
        if is_emergency(query):
            parts.append("🚨 **긴급 상황이면 먼저 전화하세요: 경찰 112 · 화재/응급 119 · 외국인종합안내 1345**"
                         if lang == "ko" else
                         "🚨 **Nếu khẩn cấp, gọi ngay: Cảnh sát 112 · Cấp cứu 119 · Tổng đài 1345 (có tiếng Việt)**")
        answer = None
        if API_KEY and best_score >= MIN_SCORE:
            try:
                with st.spinner("AI가 문서를 읽고 답변을 만드는 중..."):
                    answer = gemini_answer(query, results, lang, profile_text, API_KEY, MODEL)
            except Exception:
                answer = None
                parts.append("_(생성형 AI 연결에 실패해 문서 검색 답변으로 대신 보여 드려요.)_")
        if answer is None:
            answer = template_answer(query, results, lang)
        parts.append(answer)

        if best_score >= MIN_SCORE and best["category"] == "아르바이트":
            if rule.allowed:
                weekend = "주말·방학 무제한" if rule.weekend_unlimited else "주말 포함"
                personal = (f"👤 **내 프로필 기준**: {visa} · {course} · TOPIK {topik or '없음'} → 주 {rule.weekday_cap}시간 ({weekend})"
                            if lang == "ko" else
                            f"👤 **Theo hồ sơ của bạn**: {visa} · TOPIK {topik or 'chưa có'} → tối đa {rule.weekday_cap} giờ/tuần"
                            + (" (cuối tuần/kỳ nghỉ không giới hạn)" if rule.weekend_unlimited else " (tính cả cuối tuần)"))
            else:
                personal = f"👤 **내 프로필 기준**: {rule.note}"
            parts.append(personal)
        parts.append("ℹ️ 비자·체류에 영향을 주는 내용은 ☎1345 또는 학교 국제처에 최종 확인하세요."
                     if lang == "ko" else
                     "ℹ️ Việc liên quan đến visa nên xác nhận lại với 1345 hoặc văn phòng quốc tế của trường.")

        content = "\n\n".join(parts)
        sources = [{"title": d["title"], "source": d["source"], "url": d["url"], "score": s}
                   for d, s in results if s >= MIN_SCORE]
        with st.chat_message("assistant", avatar="🤝"):
            st.markdown(content)
            if sources:
                with st.expander("📚 근거 문서와 검색 점수"):
                    for s in sources:
                        st.markdown(f"- **{s['title']}** — 유사도 {s['score']:.2f}  \n  출처: [{s['source']}]({s['url']})")
        st.session_state.chat.append({
            "role": "assistant", "content": content, "sources": sources, "lang": lang,
            "category": best["category"] if best_score >= MIN_SCORE else "답변 불가",
        })

    asked = [m for m in st.session_state.chat if m["role"] == "assistant"]
    st.divider()
    a1, a2 = st.columns([1, 1.3])
    with a1:
        st.markdown("#### 📊 이번 세션 상담 분석")
        if asked:
            cat = pd.Series([m["category"] for m in asked]).value_counts().rename_axis("분류").reset_index(name="질문 수")
            ch = alt.Chart(vdata(cat)).mark_bar(cornerRadiusTopRight=4, cornerRadiusBottomRight=4, color=BLUE).encode(
                x=alt.X("질문 수:Q", axis=alt.Axis(tickMinStep=1, format="d"), scale=alt.Scale(domainMin=0)),
                y=alt.Y("분류:N", title=None),
                tooltip=["분류:N", "질문 수:Q"]).properties(height=max(160, 50 * len(cat)))
            st.altair_chart(ch, use_container_width=True)
            vi_share = sum(m.get("lang") == "vi" for m in asked) / len(asked)
            st.caption(f"질문 {len(asked)}개 · 베트남어 질문 비율 {vi_share:.0%}")
        else:
            st.caption("질문을 하면 분야별 상담 통계가 여기에 나타나요.")
    with a2:
        st.markdown("#### 🧪 AI 검색 성능 평가")
        ev = get_eval()
        m1, m2, m3 = st.columns(3)
        m1.metric("테스트 질문", f"{ev['n']}개")
        m2.metric("1순위 정답률", f"{ev['top1']:.0%}")
        m3.metric("상위 3개 안 정답률", f"{ev['top3']:.0%}")
        with st.expander("테스트 질문별 결과 보기 (한국어·베트남어)"):
            st.dataframe(pd.DataFrame(ev["rows"]), hide_index=True, use_container_width=True)
        st.caption("질문마다 정답 문서를 정해 두고, AI가 그 문서를 1순위로 찾는지 자동으로 채점해요. "
                   "규정이 바뀌면 문서를 고치고 이 평가를 다시 돌려 확인합니다.")

# ---------------------------------------------------------------------------
# 탭 3: 통계
# ---------------------------------------------------------------------------
with tab_stats:
    st.subheader("📈 한국의 외국인 유학생, 그리고 베트남 유학생")
    latest_total = STATS_TOTAL[-1][1]
    s1, s2, s3 = st.columns(3)
    s1.metric("전체 유학생 (2026.1)", f"{latest_total:,}명", f"2017년 대비 {latest_total / STATS_TOTAL[0][1] - 1:+.0%}")
    s2.metric("베트남 유학생 (2026.1)", f"{VN_SHARE[-1][1]:,}명", f"전체의 {VN_SHARE[-1][2]}%", delta_color="off")
    s3.metric("D-2 : D-4 (2025.7)", f"{STATS_VISA_2025_07[0][1] / sum(v for _, v in STATS_VISA_2025_07):.0%} : "
                                     f"{STATS_VISA_2025_07[1][1] / sum(v for _, v in STATS_VISA_2025_07):.0%}")

    g1, g2 = st.columns(2)
    with g1:
        st.markdown("**전체 외국인 유학생 수**")
        tdf = pd.DataFrame(STATS_TOTAL, columns=["기준", "유학생 수", "kind"])
        ch = alt.Chart(vdata(tdf)).mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4, color=BLUE).encode(
            x=alt.X("기준:N", sort=None, title=None, axis=alt.Axis(labelAngle=0)),
            y=alt.Y("유학생 수:Q", title="명", axis=alt.Axis(format="~s")),
            opacity=alt.condition(alt.datum.kind == "월별", alt.value(0.6), alt.value(1.0)),
            tooltip=["기준:N", alt.Tooltip("유학생 수:Q", format=","), alt.Tooltip("kind:N", title="구분")],
        ).properties(height=300)
        st.altair_chart(ch, use_container_width=True)
        st.caption("2017~2024는 연도별 수치, 2025.7·2026.1(옅은 막대)은 해당 월 기준 수치예요. 코로나 시기(2020) 감소 후 4년 연속 증가.")
    with g2:
        st.markdown("**국적별 유학생 (2025년 7월)**")
        ndf = pd.DataFrame(STATS_NATIONALITY_2025_07, columns=["국적", "유학생 수"])
        ndf["hl"] = ndf["국적"].eq("베트남")
        ch = alt.Chart(vdata(ndf)).mark_bar(cornerRadiusTopRight=4, cornerRadiusBottomRight=4).encode(
            y=alt.Y("국적:N", sort=None, title=None),
            x=alt.X("유학생 수:Q", title="명", axis=alt.Axis(format="~s")),
            color=alt.condition(alt.datum.hl, alt.value(BLUE), alt.value(GRAY)),
            tooltip=["국적:N", alt.Tooltip("유학생 수:Q", format=",")],
        ).properties(height=300)
        st.altair_chart(ch, use_container_width=True)
        st.caption("베트남 유학생이 1위(38.9%). 그래서 베트남어로 바로 물어볼 수 있는 도우미가 필요해요.")

    with st.expander("표로 보기"):
        st.dataframe(tdf[["기준", "유학생 수"]], hide_index=True, use_container_width=True)
        st.dataframe(ndf[["국적", "유학생 수"]], hide_index=True, use_container_width=True)
    st.caption("출처: " + " · ".join(f"[{name}]({url})" for name, url in STATS_SOURCES))

# ---------------------------------------------------------------------------
# 탭 4: 서비스 소개
# ---------------------------------------------------------------------------
with tab_about:
    st.subheader("ℹ️ 동행은 어떤 서비스인가요?")
    st.markdown(
        """
**문제** — 한국의 외국인 유학생 10명 중 4명이 베트남 학생이에요. 그런데 비자·아르바이트·보험 규정은 한국어로 쓰여 있고,
자주 바뀌고, 비자 종류·학년·TOPIK 등급마다 답이 달라요. 페이스북 그룹에 물으면 서로 다른 답이 돌아오고,
잘못 알고 일하면 벌금이나 강제퇴거까지 이어질 수 있어요.

**해결** — 동행은 내 프로필(비자, 과정, TOPIK, 입국일, 만료일)을 바탕으로
1. 해야 할 일과 기한을 자동으로 계산하고 (외국인등록 90일, 연장 신청 4개월 전, 이사 15일 등)
2. 내가 일할 수 있는 시간을 계산해 이번 주 근무 시간을 관리하고
3. 한국어·베트남어 질문에 **출처가 있는 답변**을 줘요.

**AI는 이렇게 쓰여요**
| 기능 | 사용한 AI 기술 |
|---|---|
| 문서 검색 | TF-IDF 문자 n-gram 벡터 + 코사인 유사도 (형태소 분석 없이 한국어·베트남어 모두 검색) |
| 답변 생성 (선택) | Google Gemini API — 검색된 문서만 근거로 답하도록 제한 (RAG) |
| 질문 언어 감지 | 한글/베트남어 성조 문자 판별 → 같은 언어로 답변 |
| 안전장치 | 관련 문서 점수가 낮으면 "모른다"고 답하고 1345 안내, 긴급 단어 감지 시 112·119 먼저 표시 |
| 품질 관리 | 정답이 있는 테스트 질문으로 검색 정확도를 자동 채점 |

**원칙** — 법률 자문이 아닌 *출처가 있는 정보 제공* 서비스예요. 개인정보(여권번호, 외국인등록번호)는 받지 않고,
비자에 영향을 주는 내용은 항상 출입국(☎1345)·학교 국제처에 최종 확인하도록 안내해요.

**다음 단계** — 문서를 공식 매뉴얼 중심으로 늘리기 → 베트남 유학생 30~50명과 시범 운영 → 비자 만료 알림, 서류 사진 요약 기능 추가.
"""
    )
    st.caption("만든 사람: 인공지능 001분반 · 데이터 기준일 " + CHECKED + " · Streamlit으로 제작")
