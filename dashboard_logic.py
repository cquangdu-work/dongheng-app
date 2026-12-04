"""대시보드 계산 로직 (화면과 분리해서 테스트할 수 있도록 별도 파일)"""
from __future__ import annotations

from datetime import date, datetime, timedelta

import pandas as pd

MIN_WAGE = {2026: 10320, 2027: 10700}
DAYS = ["월", "화", "수", "목", "금", "토", "일"]


def today_kst() -> date:
    try:
        from zoneinfo import ZoneInfo
        return datetime.now(ZoneInfo("Asia/Seoul")).date()
    except Exception:
        return (datetime.utcnow() + timedelta(hours=9)).date()


def minus_months(d: date, months: int) -> date:
    return (pd.Timestamp(d) - pd.DateOffset(months=months)).date()


def min_wage_for(d: date) -> int:
    return MIN_WAGE.get(d.year, MIN_WAGE[max(MIN_WAGE)] if d.year > max(MIN_WAGE) else MIN_WAGE[min(MIN_WAGE)])


def status_label(due: date | None, today: date, done: bool, kind: str = "deadline") -> str:
    """kind: deadline(기한) / auto(자동 처리) / start(신청 시작일) / event(해당 시)"""
    if done:
        return "✅ 완료"
    if due is None:
        return "ℹ️ 해당 시"
    diff = (due - today).days
    if kind == "auto":
        return "✅ 자동 처리됨" if diff <= 0 else f"⏳ D-{diff} 자동"
    if kind == "start":
        return "🔔 지금 가능" if diff <= 0 else f"⏳ D-{diff} 후 시작"
    if diff < 0:
        return f"⚠️ 기한 {-diff}일 지남"
    if diff <= 14:
        return f"🔔 D-{diff} 임박"
    return f"⏳ D-{diff}"


def build_checklist(visa: str, entry: date, arc_date: date | None, expiry: date,
                    today: date, done: dict[str, bool]) -> pd.DataFrame:
    """프로필에서 해야 할 일과 기한을 자동으로 만든다."""
    items = []
    arc_done = arc_date is not None
    items.append(("외국인등록 (입국 후 90일 이내)", entry + timedelta(days=90), "비자·체류",
                  done.get("arc", arc_done)))
    if visa == "D-2":
        nhis_due = arc_date or (entry + timedelta(days=90))
        items.append(("건강보험 자동 가입 확인 (외국인등록일)", nhis_due, "보험·의료", done.get("nhis", False)))
    else:
        items.append(("건강보험 자동 가입 (입국 6개월 후)", entry + timedelta(days=182), "보험·의료",
                      done.get("nhis", False)))
        items.append(("아르바이트 허가 신청 가능일 (입국 6개월 후)", entry + timedelta(days=182), "아르바이트",
                      done.get("work6m", False)))
    ext_start = minus_months(expiry, 4)
    items.append((f"체류기간 연장 신청 시작 ({ext_start:%Y-%m-%d}부터)", ext_start, "비자·체류",
                  done.get("ext_start", False)))
    items.append(("체류기간 만료일 (이 날까지 연장 완료)", expiry, "비자·체류", done.get("expiry", False)))
    items.append(("이사 시 체류지 변경신고 (15일 이내)", None, "비자·체류", done.get("move", False)))
    items.append(("근무처 변경 시 시간제취업 허가 재신청", None, "아르바이트", done.get("newjob", False)))

    keys = ["arc", "nhis"] + (["work6m"] if visa == "D-4" else []) + ["ext_start", "expiry", "move", "newjob"]
    kinds = {"arc": "deadline", "nhis": "auto", "work6m": "start", "ext_start": "start",
             "expiry": "deadline", "move": "event", "newjob": "event"}
    rows = []
    items_due = {k: it[1] for k, it in zip(keys, items)}
    for key, (task, due, cat, is_done) in zip(keys, items):
        rows.append({
            "key": key,
            "완료": bool(is_done),
            "할 일": task,
            "분류": cat,
            "기한": due.strftime("%Y-%m-%d") if due else "-",
            "상태": status_label(due, today, bool(is_done), kinds[key]),
            "_days": (due - today).days if due else 9999,
            "kind": kinds[key],
        })
    df = pd.DataFrame(rows).sort_values("_days", kind="stable").reset_index(drop=True)
    df["due"] = [items_due[k] for k in df["key"]]
    return df


def weekly_hours_summary(hours: pd.DataFrame, cap: int, weekend_unlimited: bool) -> dict:
    """요일별 근무시간 → 상한 대비 사용량"""
    h = hours.copy()
    h["시간"] = pd.to_numeric(h["시간"], errors="coerce").fillna(0).clip(lower=0)
    weekday = float(h.loc[h["요일"].isin(DAYS[:5]), "시간"].sum())
    weekend = float(h.loc[h["요일"].isin(DAYS[5:]), "시간"].sum())
    counted = weekday if weekend_unlimited else weekday + weekend
    remaining = cap - counted
    return {
        "weekday": weekday,
        "weekend": weekend,
        "counted": counted,
        "total": weekday + weekend,
        "remaining": remaining,
        "over": remaining < 0,
        "ratio": (counted / cap) if cap else 0.0,
    }
