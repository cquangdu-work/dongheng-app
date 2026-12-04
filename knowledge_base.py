"""
동행(Đồng Hành) 지식 베이스
- 공식 기관 자료와 이를 인용한 안내 페이지를 요약한 문서 모음입니다.
- 각 문서에는 출처(source), 링크(url), 마지막 확인일(checked)이 있습니다.
- keywords_vi: 베트남어 질문도 검색되도록 넣은 베트남어·영어 키워드
- summary_vi: 베트남어 질문에 답할 때 보여 줄 짧은 요약
"""

CHECKED = "2026-12-04"

DOCS = [
    {
        "id": "d2_undergrad_hours",
        "category": "아르바이트",
        "title": "D-2 학부생(전문학사·학사) 아르바이트 허용 시간",
        "content": (
            "D-2 전문학사·학사 과정 유학생의 시간제취업 허용 시간은 한국어 능력 기준 충족 여부에 따라 다릅니다. "
            "기준 미충족 시 주 10시간이며 주말·공휴일·방학도 이 상한 안에서 계산합니다. "
            "기준 충족 시 주중 주 25시간, 주말·공휴일·방학은 시간 제한이 없습니다. "
            "한국어 기준: 전문학사 TOPIK 3급, 학사 1~2학년 TOPIK 3급, 학사 3~4학년 TOPIK 4급(또는 KIIP 해당 단계). "
            "기준을 충족하고 인증대학 재학·성적 우수·한국어 우수 중 하나에 해당하면 주중 5시간이 추가되어 주 30시간입니다."
        ),
        "keywords_vi": "làm thêm part-time giờ làm thêm đại học cử nhân cao đẳng D-2 topik 3 topik 4 cuối tuần nghỉ hè 25 giờ 10 giờ 30 giờ arbeit work hours undergraduate",
        "summary_vi": (
            "D-2 hệ cao đẳng/đại học: chưa đạt chuẩn tiếng Hàn → tối đa 10 giờ/tuần (tính cả cuối tuần, kỳ nghỉ). "
            "Đạt chuẩn (cao đẳng & năm 1–2: TOPIK 3; năm 3–4: TOPIK 4) → 25 giờ/tuần ngày thường, cuối tuần/lễ/kỳ nghỉ không giới hạn. "
            "Thêm trường được chứng nhận, điểm giỏi hoặc tiếng Hàn giỏi → 30 giờ/tuần."
        ),
        "source": "Seoulstart D-2 가이드 (법무부 체류안내매뉴얼 2026.9.18 인용)",
        "url": "https://seoulstart.com/guides/d-2-visa-guide",
    },
    {
        "id": "d2_grad_hours",
        "category": "아르바이트",
        "title": "D-2 대학원생(석사·박사) 아르바이트 허용 시간",
        "content": (
            "D-2 석사·박사 과정 유학생은 TOPIK 4급 기준을 충족하지 못하면 주 15시간(주말·방학 포함)까지 일할 수 있습니다. "
            "기준 충족 시 주중 주 30시간, 주말·공휴일·방학은 시간 제한이 없습니다. "
            "인증대학 재학·성적 우수·한국어 우수 중 하나에 해당하면 주중 주 35시간까지 가능합니다. "
            "D-2-5(연구 과정)는 일반 시간제취업 허용 대상 목록에 포함되지 않습니다."
        ),
        "keywords_vi": "thạc sĩ tiến sĩ cao học sau đại học làm thêm giờ 15 giờ 30 giờ 35 giờ graduate master phd D-2-3 D-2-4 nghiên cứu",
        "summary_vi": (
            "D-2 thạc sĩ/tiến sĩ: chưa có TOPIK 4 → tối đa 15 giờ/tuần (tính cả cuối tuần). "
            "Có TOPIK 4 → 30 giờ/tuần ngày thường, cuối tuần/kỳ nghỉ không giới hạn; thêm điều kiện ưu đãi → 35 giờ. "
            "D-2-5 (nghiên cứu) không thuộc diện làm thêm thông thường."
        ),
        "source": "Seoulstart D-2 가이드 (법무부 체류안내매뉴얼 2026.9.18 인용)",
        "url": "https://seoulstart.com/guides/d-2-visa-guide",
    },
    {
        "id": "d4_hours",
        "category": "아르바이트",
        "title": "D-4 어학연수생 아르바이트 허용 시간",
        "content": (
            "D-4 일반연수(어학연수)생의 한국어 기준은 TOPIK 2급 또는 KIIP 2단계입니다. "
            "2026년 7월 하이코리아 통합 매뉴얼을 정리한 자료에 따르면 기준 미충족 주 10시간, 기준 충족 주 20시간, 우대요건 인정 시 주 25시간입니다. "
            "D-4는 주말·방학 무제한 규정이 적용되지 않아 허가받은 주당 시간 안에서만 일해야 합니다. "
            "다만 학교 안내마다 D-4 시간 기준이 다르게 적혀 있는 경우가 있으므로 신청 전 어학당과 1345에 꼭 확인하세요."
        ),
        "keywords_vi": "D-4 học tiếng du học tiếng visa tiếng hàn làm thêm topik 2 10 giờ 20 giờ 25 giờ language student part time",
        "summary_vi": (
            "D-4 học tiếng: chuẩn là TOPIK 2 (hoặc KIIP 2). Theo bản tổng hợp hướng dẫn HiKorea 7/2026: chưa đạt → 10 giờ/tuần, "
            "đạt → 20 giờ, có điều kiện ưu đãi → 25 giờ. D-4 KHÔNG được làm không giới hạn vào cuối tuần/kỳ nghỉ. "
            "Các trường ghi khác nhau, nên hỏi văn phòng trường tiếng và tổng đài 1345 trước khi xin phép."
        ),
        "source": "Jobploy 2026 유학생 시간제취업 가이드 (하이코리아 2026.7.9 공지 정리)",
        "url": "https://www.jobploy.kr/content/2026-international-student-part-time-work-permit-guide",
    },
    {
        "id": "d4_eligibility",
        "category": "아르바이트",
        "title": "D-4 아르바이트 신청 조건 (입국 6개월, 출석률)",
        "content": (
            "D-4 연수생은 입국일(또는 자격 변경일)로부터 6개월이 지나야 시간제취업 허가를 신청할 수 있습니다. "
            "완료한 학기의 평균 출석률이 90% 이상이어야 하며, 허가는 최대 6개월, 근무처 1곳으로 제한됩니다. "
            "6개월 전에 일하면 무허가 취업으로 강제퇴거 사유가 될 수 있습니다."
        ),
        "keywords_vi": "D-4 mới sang 6 tháng khi nào được đi làm thêm chuyên cần 90% điểm danh một nơi làm vừa sang bao lâu",
        "summary_vi": (
            "D-4 chỉ được xin phép làm thêm sau 6 tháng kể từ ngày nhập cảnh, chuyên cần các kỳ đã học ≥ 90%. "
            "Giấy phép tối đa 6 tháng và chỉ 1 nơi làm. Làm trước 6 tháng có thể bị trục xuất."
        ),
        "source": "Seoulstart 유학생 아르바이트 가이드 (2026.10 확인)",
        "url": "https://seoulstart.com/zh-tw/guides/part-time-work-student-visa-korea-guide",
    },
    {
        "id": "work_permit",
        "category": "아르바이트",
        "title": "시간제취업 허가는 일하기 전에 반드시 받아야 합니다",
        "content": (
            "D-2·D-4 유학생은 아르바이트를 시작하기 전에 관할 출입국·외국인관서에서 시간제취업 허가를 받아야 합니다. "
            "학교 국제처(어학당)의 시간제취업 확인서를 받은 뒤 하이코리아 또는 방문으로 신청합니다. "
            "허가 유효기간은 체류기간 내 최대 1년이며 D-2는 동시에 최대 2곳까지 가능합니다. "
            "근무처를 바꾸면 새 근무처에서 일하기 전에 다시 허가를 받아야 합니다. 심사 중에 먼저 일하면 무허가 취업이 될 수 있습니다."
        ),
        "keywords_vi": "giấy phép làm thêm xin phép đi làm thủ tục hikorea đổi chỗ làm mới chuyển chỗ làm permit 시간제취업 hồ sơ",
        "summary_vi": (
            "Phải có giấy phép làm thêm (시간제취업 허가) TRƯỚC khi bắt đầu làm. Lấy xác nhận của văn phòng quốc tế trường, "
            "rồi nộp trên HiKorea hoặc tại cục xuất nhập cảnh. Giấy phép tối đa 1 năm; D-2 tối đa 2 nơi cùng lúc. "
            "Đổi chỗ làm phải xin giấy phép mới trước khi làm ở chỗ mới."
        ),
        "source": "Seoulstart D-2 가이드 (Study in Korea 인용)",
        "url": "https://seoulstart.com/guides/d-2-visa-guide",
    },
    {
        "id": "work_refusal",
        "category": "아르바이트",
        "title": "아르바이트 허가가 거절될 수 있는 경우 (성적·출석)",
        "content": (
            "직전 학기 평균 성적이 C(2.0) 미만이고 학업과 병행이 어렵다고 판단되면 허가가 거절될 수 있습니다. "
            "어학연수생은 완료한 학기 평균 출석률이 90% 미만이면 거절될 수 있습니다."
        ),
        "keywords_vi": "bị từ chối giấy phép điểm thấp điểm C chuyên cần dưới 90% không được cấp phép refused",
        "summary_vi": "Có thể bị từ chối giấy phép nếu điểm trung bình kỳ trước dưới C (2.0), hoặc (học tiếng) chuyên cần dưới 90%.",
        "source": "Seoulstart D-2 가이드 (하이코리아 인용)",
        "url": "https://seoulstart.com/guides/d-2-visa-guide",
    },
    {
        "id": "work_penalty",
        "category": "아르바이트",
        "title": "무허가 아르바이트 처벌",
        "content": (
            "허가 없이 일한 유학생은 3년 이하의 징역 또는 3천만 원 이하의 벌금에 처해질 수 있습니다. "
            "출입국은 자진 출국을 권고하거나 강제퇴거할 수도 있습니다. 고용주도 책임을 질 수 있습니다."
        ),
        "keywords_vi": "làm chui làm không phép bị phạt trục xuất phạt tiền 30 triệu won đi tù illegal work penalty bất hợp pháp",
        "summary_vi": "Làm thêm không phép: có thể bị phạt tù đến 3 năm hoặc phạt tiền đến 30 triệu won, bị khuyến cáo xuất cảnh hoặc trục xuất.",
        "source": "Seoulstart D-2 가이드 (찾기쉬운 생활법령정보 인용)",
        "url": "https://seoulstart.com/guides/d-2-visa-guide",
    },
    {
        "id": "restricted_jobs",
        "category": "아르바이트",
        "title": "유학생이 할 수 없는 아르바이트 업종",
        "content": (
            "제조업·건설업, 선원, 배달대행 기사·방문 과외 같은 특수형태 근로, 파견·중개 형태, 유흥업소 등은 제한됩니다. "
            "제조업은 TOPIK 4급 이상이면 예외적으로 허용되지만 건설업은 계속 제외됩니다. "
            "편의점·카페·식당 보조는 허가 사례가 많습니다. 업종이 애매하면 계약 전에 1345에 확인하세요."
        ),
        "keywords_vi": "ngành nghề cấm làm nhà máy xây dựng giao hàng shipper quán bar karaoke gia sư được làm gì công việc nào hợp pháp cafe tiện lợi nhà hàng",
        "summary_vi": (
            "Bị hạn chế: nhà máy, xây dựng, thuyền viên, giao hàng/shipper, gia sư tại nhà, qua môi giới/phái cử, quán bar/giải trí đêm. "
            "Nhà máy được ngoại lệ nếu TOPIK 4 trở lên; xây dựng thì không. Cửa hàng tiện lợi, quán cà phê, phụ bếp nhà hàng thường được cấp phép."
        ),
        "source": "Seoulstart D-2 가이드 / 동서대 한국어교육원 안내",
        "url": "https://seoulstart.com/guides/d-2-visa-guide",
    },
    {
        "id": "visa_extension",
        "category": "비자·체류",
        "title": "체류기간 연장 신청 시기와 수수료",
        "content": (
            "체류기간 연장은 만료일 4개월 전부터 하이코리아 또는 관할 출입국에서 신청할 수 있습니다. "
            "만료일을 넘기면 범칙금이 부과되고 이후 신청에 불리할 수 있습니다. "
            "연장 수수료는 6만 원입니다. 여유 있게 미리 신청하세요."
        ),
        "keywords_vi": "gia hạn visa hết hạn visa khi nào gia hạn phí gia hạn 4 tháng quá hạn extension expire hikorea",
        "summary_vi": "Gia hạn visa: nộp từ 4 tháng trước ngày hết hạn, qua HiKorea hoặc cục xuất nhập cảnh. Phí 60.000 won. Quá hạn sẽ bị phạt và ảnh hưởng hồ sơ sau này.",
        "source": "Seoulstart D-2 가이드 / 출입국관리법 정리 자료",
        "url": "https://www.hikorea.go.kr",
    },
    {
        "id": "alien_registration",
        "category": "비자·체류",
        "title": "외국인등록(외국인등록증) 기한",
        "content": (
            "입국 후 90일 이내에 외국인등록을 해야 합니다. 지문·사진이 필요해 방문이 원칙이고 수수료는 3만 원입니다. "
            "외국인등록증이 없으면 은행 계좌 개설, 건강보험 가입, 대부분의 계약이 어렵습니다."
        ),
        "keywords_vi": "thẻ người nước ngoài thẻ cư trú ARC đăng ký người nước ngoài 90 ngày mới sang làm thẻ alien registration card",
        "summary_vi": "Phải đăng ký người nước ngoài (làm thẻ ARC) trong 90 ngày kể từ ngày nhập cảnh, đến trực tiếp, phí 30.000 won. Không có thẻ thì khó mở tài khoản ngân hàng, bảo hiểm, ký hợp đồng.",
        "source": "찾기쉬운 생활법령정보 (Seoulstart 인용)",
        "url": "https://www.easylaw.go.kr",
    },
    {
        "id": "address_change",
        "category": "비자·체류",
        "title": "이사하면 15일 이내 체류지 변경신고",
        "content": (
            "외국인등록을 한 유학생이 이사하면 전입한 날부터 15일 이내에 체류지 변경신고를 해야 합니다. "
            "하이코리아 온라인이나 주민센터·출입국에서 무료로 신고할 수 있습니다. "
            "신고하지 않으면 출입국관리법 위반으로 100만 원 이하의 벌금 대상이 될 수 있습니다."
        ),
        "keywords_vi": "chuyển nhà đổi địa chỉ báo địa chỉ mới 15 ngày khai báo chỗ ở chuyển trọ move address change",
        "summary_vi": "Chuyển nhà phải khai báo địa chỉ mới trong 15 ngày (HiKorea hoặc 주민센터, miễn phí). Không khai báo có thể bị phạt đến 1 triệu won.",
        "source": "찾기쉬운 생활법령정보 (출입국관리법 제36조)",
        "url": "https://www.easylaw.go.kr/CSA/template/hwp/csm/2853/2-3-1-1/parsed/content.view.html",
    },
    {
        "id": "health_insurance",
        "category": "보험·의료",
        "title": "유학생 국민건강보험 가입 시기와 보험료",
        "content": (
            "D-2 유학생은 입국일(최초 입국 시 외국인등록일)에 국민건강보험에 자동 가입됩니다. "
            "D-4 일반연수생은 입국일로부터 6개월이 지난 날 자동 가입됩니다. "
            "2026년 유학생 월 보험료는 79,320원입니다(연소득 360만 원·재산 1억 3,500만 원 이하일 때 50% 경감 적용 금액). "
            "문의: 국민건강보험공단 1577-1000."
        ),
        "keywords_vi": "bảo hiểm y tế bảo hiểm sức khỏe phí bảo hiểm mỗi tháng đi khám bệnh viện NHIS 79320 health insurance",
        "summary_vi": (
            "Bảo hiểm y tế quốc dân: D-2 tự động tham gia từ ngày đăng ký người nước ngoài (lần đầu sang); D-4 tự động tham gia sau 6 tháng. "
            "Phí năm 2026: 79.320 won/tháng (mức đã giảm 50% cho du học sinh). Hỏi NHIS: 1577-1000."
        ),
        "source": "성신여대 국제처 공지 (국민건강보험공단 안내, 2026)",
        "url": "https://sungshin.ac.kr/bbs/main_eng/4941/152421/artclView.do",
    },
    {
        "id": "min_wage",
        "category": "아르바이트",
        "title": "최저임금 (2026년·2027년)",
        "content": (
            "2026년 최저임금은 시간당 10,320원입니다. 2027년 1월 1일부터는 시간당 10,700원(월 환산 2,236,300원)이 적용됩니다. "
            "최저임금은 내국인·외국인, 아르바이트 여부와 관계없이 똑같이 적용됩니다. 임금 체불은 고용노동부 1350에 상담하세요."
        ),
        "keywords_vi": "lương tối thiểu lương giờ bao nhiêu tiền một giờ 10320 10700 bị quỵt lương trả lương thấp minimum wage",
        "summary_vi": "Lương tối thiểu 2026: 10.320 won/giờ. Từ 1/1/2027: 10.700 won/giờ. Áp dụng như nhau cho người nước ngoài và làm thêm. Bị nợ lương: gọi 1350.",
        "source": "고용노동부 최저임금 고시 (2026.8.5)",
        "url": "https://www.minimumwage.go.kr",
    },
    {
        "id": "emergency",
        "category": "긴급",
        "title": "긴급 연락처",
        "content": (
            "범죄·사고: 경찰 112. 화재·응급 환자: 119. 비자·체류 문의: 외국인종합안내센터 1345(다국어). "
            "다문화가족·생활 상담: 다누리콜센터 1577-1366(13개 언어). "
            "베트남 국민 보호 콜센터(베트남 외교부): +84 981 84 84 84."
        ),
        "keywords_vi": "khẩn cấp cấp cứu cảnh sát tai nạn bị bắt bị đánh gọi số nào đại sứ quán bảo hộ công dân emergency police ambulance cứu tôi nguy hiểm",
        "summary_vi": (
            "Khẩn cấp: Cảnh sát 112 · Cứu hỏa/Cấp cứu 119 · Hỏi về visa 1345 (có tiếng Việt) · Danuri 1577-1366 · "
            "Tổng đài bảo hộ công dân Bộ Ngoại giao VN: +84 981 84 84 84."
        ),
        "source": "하이코리아 / 안산시 외국인 안내 / 베트남 외교부",
        "url": "https://www.hikorea.go.kr",
    },
    {
        "id": "banned_universities",
        "category": "비자·체류",
        "title": "2026년 학생 비자 발급이 제한된 20개 대학",
        "content": (
            "교육부는 2026년 2월 12일 외국인 유학생 관리 미흡을 이유로 20개 기관(학위과정 16, 어학과정 4)의 "
            "2026년 가을 학기부터 1년간 학생 비자 발급을 제한한다고 발표했습니다. "
            "지원하거나 재학 중인 학교가 목록에 있다면 학교와 영사관에 직접 문의하세요."
        ),
        "keywords_vi": "trường bị cấm cấp visa trường bị hạn chế danh sách 20 trường chọn trường an toàn university banned visa",
        "summary_vi": "Ngày 12/2/2026 Bộ Giáo dục Hàn cấm 20 cơ sở (16 hệ đại học, 4 hệ học tiếng) cấp visa du học trong 1 năm từ kỳ thu 2026. Nếu trường bạn có trong danh sách, hỏi trường và lãnh sự quán.",
        "source": "Seoulstart D-2 가이드 (교육부 발표 인용)",
        "url": "https://seoulstart.com/ko/guides/d-2-visa-guide",
    },
]

# 검색 성능 평가용 질문 (질문, 정답 문서 id)
EVAL_SET = [
    ("학부 2학년인데 TOPIK 3급 있으면 주에 몇 시간 일할 수 있어요?", "d2_undergrad_hours"),
    ("Mình học năm 2 đại học, có TOPIK 3 thì được làm thêm bao nhiêu giờ?", "d2_undergrad_hours"),
    ("석사 과정 유학생 아르바이트 시간", "d2_grad_hours"),
    ("Học thạc sĩ thì được làm thêm mấy giờ một tuần?", "d2_grad_hours"),
    ("어학연수생 D-4 알바 몇 시간 가능?", "d4_hours"),
    ("D-4 học tiếng được làm thêm bao nhiêu giờ?", "d4_hours"),
    ("어학당 온 지 3개월인데 알바해도 되나요?", "d4_eligibility"),
    ("Mới sang được 3 tháng có đi làm thêm được không?", "d4_eligibility"),
    ("알바 시작하기 전에 허가 받아야 해요?", "work_permit"),
    ("Đổi chỗ làm mới có cần xin phép lại không?", "work_permit"),
    ("성적이 C 미만이면 시간제취업 허가 거절돼요?", "work_refusal"),
    ("Làm chui bị phát hiện thì bị phạt gì?", "work_penalty"),
    ("허가 없이 일하면 어떤 처벌을 받나요?", "work_penalty"),
    ("배달 아르바이트 해도 되나요?", "restricted_jobs"),
    ("Làm shipper giao hàng có được không?", "restricted_jobs"),
    ("비자 연장은 언제부터 신청할 수 있어요?", "visa_extension"),
    ("Visa sắp hết hạn, khi nào thì gia hạn được?", "visa_extension"),
    ("외국인등록증은 입국 후 언제까지 만들어야 해요?", "alien_registration"),
    ("Làm thẻ người nước ngoài trong bao nhiêu ngày?", "alien_registration"),
    ("이사했는데 주소 신고는 언제까지?", "address_change"),
    ("Chuyển nhà thì phải khai báo địa chỉ không?", "address_change"),
    ("유학생 건강보험료 한 달에 얼마예요?", "health_insurance"),
    ("Bảo hiểm y tế mỗi tháng đóng bao nhiêu?", "health_insurance"),
    ("2027년 최저시급 얼마예요?", "min_wage"),
    ("Lương làm thêm tối thiểu một giờ bao nhiêu?", "min_wage"),
    ("사고 났을 때 어디로 전화해요?", "emergency"),
    ("Bị tai nạn thì gọi số nào?", "emergency"),
    ("비자 발급 제한된 대학 목록이 있나요?", "banned_universities"),
]

# 한국 내 외국인 유학생 통계 (법무부 출입국·외국인정책본부 통계, 언론 보도 인용)
STATS_TOTAL = [
    # (기준, 전체 유학생 수, 기준 설명)
    ("2017", 135087, "연도별"),
    ("2018", 160671, "연도별"),
    ("2019", 180131, "연도별"),
    ("2020", 153361, "연도별"),
    ("2021", 163699, "연도별"),
    ("2022", 197234, "연도별"),
    ("2023", 226507, "연도별"),
    ("2024", 263775, "연도별"),
    ("2025.7", 272573, "월별"),
    ("2026.1", 305807, "월별"),
]

STATS_NATIONALITY_2025_07 = [
    ("베트남", 106152),
    ("중국", 71509),
    ("우즈베키스탄", 16934),
    ("몽골", 16832),
    ("네팔", 13285),
    ("기타", 272573 - (106152 + 71509 + 16934 + 16832 + 13285)),
]

STATS_VISA_2025_07 = [("D-2 (학위과정)", 190061), ("D-4 (어학연수 등)", 82512)]

STATS_SOURCES = [
    ("세계일보·연합뉴스 (법무부 출입국·외국인정책본부 통계월보), 2025.9.1", "https://www.segye.com/newsView/20250901511845"),
    ("Tuổi Trẻ (한국 법무부 자료, 2026.1.31 기준), 2026.2.23", "https://tuoitre.vn/han-quoc-don-ky-luc-305-807-du-hoc-sinh-viet-nam-dan-dau-20260223113051192.htm"),
]

VN_SHARE = [("2025.7", 106152, 38.9), ("2026.1", 115939, 37.9)]

# 한국어 구어체 질문도 잘 찾도록 넣은 한국어 키워드
KEYWORDS_KO = {
    "d2_undergrad_hours": "학부 대학생 전문대 학년 알바 몇 시간 주말 방학 무제한 토픽",
    "d2_grad_hours": "대학원 석사 박사 알바 몇 시간 연구생",
    "d4_hours": "어학연수 어학당 알바 몇 시간 토픽 2급",
    "d4_eligibility": "어학당 온 지 몇 개월 입국 3개월 6개월 언제부터 알바 가능 출석률",
    "work_permit": "알바 허가 신청 방법 확인서 근무처 변경 새 알바",
    "work_refusal": "허가 거절 불허 성적 학점 출석",
    "work_penalty": "몰래 무허가 불법 걸리면 처벌 벌금 추방",
    "restricted_jobs": "배달 쿠팡 배민 라이더 공장 공사장 노래방 술집 과외 업종 해도 되나요",
    "visa_extension": "비자 연장 만료 언제 수수료",
    "alien_registration": "외국인등록증 아이디카드 ARC 발급 입국 후",
    "address_change": "이사 주소 변경 신고 전입",
    "health_insurance": "건강보험 보험료 병원 의료보험 얼마",
    "min_wage": "최저시급 시급 월급 임금 체불",
    "emergency": "사고 났을 때 전화 번호 긴급 신고 도움 대사관 다쳤어요 어디로 연락",
    "banned_universities": "비자 발급 제한 대학 목록 금지 학교",
}
