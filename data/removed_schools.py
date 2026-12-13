# -*- coding: utf-8 -*-
"""공식 자료로 확인되지 않아 목록에서 뺀 학교·지역의 정정 안내 페이지.
기존 주소를 404로 지우지 않고 짧은 안내(noindex, canonical 자기 자신)로 남긴다. sitemap·llms.txt·목록에는 넣지 않는다."""

NOTICES = [
    {
        "path": "school/clark-international-school.html",
        "name": "클라크 국제학교",
        "name_en": "Clark International School",
        "country": "필리핀",
        "cslug": "philippines",
        "checked": "2026-12-13",
        "kind": "school",
        "detail": ("이 이름의 학교 공식 홈페이지를 찾지 못했고, IB 월드스쿨 검색(ibo.org), Cambridge International 학교 검색, "
                   "College Board AP Course Ledger, ACS WASC 인증 학교 목록에서도 같은 이름의 학교가 검색되지 않았습니다."),
    },
    {
        "path": "city/philippines-3.html",
        "name": "클라크",
        "name_en": "Clark",
        "country": "필리핀",
        "cslug": "philippines",
        "checked": "2026-12-13",
        "kind": "city",
        "detail": ("이 지역 페이지에 있던 ‘클라크 국제학교(Clark International School)’가 공식 자료로 확인되지 않아 목록에서 제외했습니다."),
    },
]
