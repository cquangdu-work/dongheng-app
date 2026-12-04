"""
동행 AI 엔진
1) 문서 검색(RAG의 Retrieval): TF-IDF 문자 n-gram + 코사인 유사도
   - 한국어·베트남어 모두 형태소 분석기 없이 검색되도록 문자 단위 n-gram 사용
2) 질문 언어 감지 / 긴급 상황 감지
3) (선택) Gemini API가 설정되어 있으면 검색된 문서만 근거로 답변 생성
4) 프로필 기반 아르바이트 허용 시간 계산
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date, timedelta

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from knowledge_base import DOCS, EVAL_SET, KEYWORDS_KO

MIN_SCORE = 0.07  # 이 점수보다 낮으면 "확실한 정보 없음"으로 처리

EMERGENCY_WORDS = [
    "사고", "응급", "다쳤", "폭행", "체포", "경찰", "죽고", "자해", "위험", "살려",
    "tai nạn", "cấp cứu", "bị đánh", "bị bắt", "cảnh sát", "muốn chết", "tự tử", "nguy hiểm", "cứu tôi",
]

VI_CHARS = set("ăâđêôơưàáạảãằắặẳẵầấậẩẫèéẹẻẽềếệểễìíịỉĩòóọỏõồốộổỗờớợởỡùúụủũừứựửữỳýỵỷỹ")


def detect_lang(text: str) -> str:
    """한글이 있으면 'ko', 베트남어 성조 문자가 있으면 'vi', 그 외 'ko'."""
    if re.search(r"[가-힣]", text):
        return "ko"
    if any(ch in VI_CHARS for ch in text.lower()):
        return "vi"
    return "ko"


def is_emergency(text: str) -> bool:
    t = text.lower()
    return any(w in t for w in EMERGENCY_WORDS)


def _doc_text(d: dict) -> str:
    return " ".join([d["title"], d["title"], d["content"], d["keywords_vi"], d["summary_vi"], d["category"],
                     KEYWORDS_KO.get(d["id"], ""), KEYWORDS_KO.get(d["id"], "")])


class Retriever:
    def __init__(self, docs: list[dict] = DOCS):
        self.docs = docs
        self.vectorizer = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4), sublinear_tf=True)
        self.matrix = self.vectorizer.fit_transform([_doc_text(d).lower() for d in docs])

    def search(self, query: str, k: int = 3) -> list[tuple[dict, float]]:
        q = self.vectorizer.transform([query.lower()])
        scores = cosine_similarity(q, self.matrix)[0]
        order = np.argsort(-scores)[:k]
        return [(self.docs[i], float(scores[i])) for i in order]

    def evaluate(self, eval_set=EVAL_SET) -> dict:
        top1 = top3 = 0
        rows = []
        for q, answer in eval_set:
            res = self.search(q, k=3)
            ids = [d["id"] for d, _ in res]
            hit1 = ids[0] == answer
            hit3 = answer in ids
            top1 += hit1
            top3 += hit3
            rows.append({"질문": q, "정답 문서": answer, "AI 1순위": ids[0], "1순위 정답": "✅" if hit1 else "❌"})
        n = len(eval_set)
        return {"n": n, "top1": top1 / n, "top3": top3 / n, "rows": rows}


# ---------------------------------------------------------------------------
# 아르바이트 허용 시간 계산 (법무부 체류안내매뉴얼 2026 기준 정리)
# ---------------------------------------------------------------------------
@dataclass
class WorkRule:
    allowed: bool
    weekday_cap: int          # 주중(또는 전체) 주당 상한
    weekend_unlimited: bool   # 주말·공휴일·방학 무제한 여부
    topik_required: int
    meets_language: bool
    note: str


def topik_requirement(visa: str, course: str) -> int:
    if visa == "D-4":
        return 2
    if course in ("전문학사", "학사 1~2학년"):
        return 3
    return 4  # 학사 3~4학년, 석사·박사


def work_rule(visa: str, course: str, topik: int, bonus: bool,
              entry_date: date | None, today: date, attendance_ok: bool = True) -> WorkRule:
    req = topik_requirement(visa, course)
    met = topik >= req
    if visa == "D-4":
        if entry_date and today < entry_date + timedelta(days=182):
            return WorkRule(False, 0, False, req, met,
                            "D-4는 입국 6개월이 지나야 시간제취업 허가를 신청할 수 있어요.")
        if not attendance_ok:
            return WorkRule(False, 0, False, req, met, "출석률 90% 미만이면 허가가 거절될 수 있어요.")
        cap = 10 if not met else (25 if bonus else 20)
        return WorkRule(True, cap, False, req, met,
                        "D-4는 주말·방학도 같은 주당 상한 안에서 일해야 해요. 학교마다 안내가 달라 1345 확인이 필요해요.")
    grad = course == "석사·박사"
    if not met:
        cap = 15 if grad else 10
        return WorkRule(True, cap, False, req, met,
                        f"한국어 기준(TOPIK {req}급) 미충족: 주말·방학 포함 주 {cap}시간까지.")
    cap = (30 if grad else 25) + (5 if bonus else 0)
    return WorkRule(True, cap, True, req, met,
                    f"한국어 기준 충족: 주중 주 {cap}시간, 주말·공휴일·방학은 시간 제한 없음(허가 범위 내).")


# ---------------------------------------------------------------------------
# 답변 생성
# ---------------------------------------------------------------------------
def template_answer(query: str, results: list[tuple[dict, float]], lang: str) -> str:
    """API 키가 없을 때: 가장 관련 높은 문서를 근거로 답변을 구성."""
    best, score = results[0]
    if score < MIN_SCORE:
        if lang == "vi":
            return ("Mình chưa có thông tin chắc chắn cho câu hỏi này trong kho tài liệu. "
                    "Bạn hãy hỏi tổng đài 1345 (có tiếng Việt) hoặc văn phòng sinh viên quốc tế của trường nhé.")
        return ("지식 베이스에서 확실한 정보를 찾지 못했어요. 외국인종합안내센터 ☎1345 또는 학교 국제처에 문의해 주세요.")
    body = best["summary_vi"] if lang == "vi" else best["content"]
    extra = [d for d, s in results[1:] if s >= MIN_SCORE * 1.5]
    if extra and lang == "ko":
        rel = ", ".join(d["title"] for d in extra)
        body += "\n\n🔎 함께 보면 좋은 정보: " + rel
    return body


def gemini_answer(query: str, results: list[tuple[dict, float]], lang: str, profile_text: str,
                  api_key: str, model: str = "gemini-2.5-flash", timeout: int = 30) -> str:
    """검색된 문서만 근거로 Gemini가 답변하도록 요청 (REST API)."""
    import requests

    context = "\n\n".join(
        f"[{i+1}] {d['title']}\n{d['content']}\n(출처: {d['source']})" for i, (d, _) in enumerate(results)
    )
    language = "베트남어" if lang == "vi" else "한국어"
    prompt = (
        "당신은 한국에 있는 베트남 유학생을 돕는 상담 도우미 '동행'입니다.\n"
        "규칙:\n"
        "1. 아래 [문서]에 있는 내용만 근거로 답하세요. 문서에 없으면 모른다고 말하고 ☎1345 또는 학교 국제처를 안내하세요.\n"
        "2. 답변 끝에 근거 문서 번호를 [1]처럼 표시하세요.\n"
        "3. 비자·체류 자격에 영향을 주는 내용이면 출입국 또는 학교에 최종 확인하라고 덧붙이세요.\n"
        "4. 사용자 프로필을 고려해 개인에게 맞게 답하세요. 여권번호 같은 개인정보는 묻지 마세요.\n"
        f"5. {language}로, 5문장 이내로 쉽게 답하세요.\n\n"
        f"[사용자 프로필]\n{profile_text}\n\n[문서]\n{context}\n\n[질문]\n{query}"
    )
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    resp = requests.post(
        url,
        headers={"x-goog-api-key": api_key, "Content-Type": "application/json"},
        json={"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"temperature": 0.2}},
        timeout=timeout,
    )
    resp.raise_for_status()
    data = resp.json()
    return data["candidates"][0]["content"]["parts"][0]["text"]
