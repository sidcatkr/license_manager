"""core 모듈(License, 자식 클래스, recommend) 테스트."""

from license_manager.core import recommend
from license_manager.subclass import PermissiveLicense
from license_manager.utils import build_catalog


def _permissive_answers():
    # 허용형 라이선스를 가리키는 답변 묶음
    return {
        "allow_commercial": True,
        "share_changes": False,
        "is_network_service": False,
        "needs_patent_grant": False,
        "wants_simple": True,
    }


def _network_answers():
    # 네트워크 서비스(AGPL)를 가리키는 답변 묶음
    return {
        "allow_commercial": False,
        "share_changes": True,
        "is_network_service": True,
        "needs_patent_grant": False,
        "wants_simple": False,
    }


def test_license_summary_lists_permissions():
    # 요약에는 권한 태그가 들어있어야 한다
    summary = build_catalog()["MIT"].summary()
    assert "commercial-use" in summary


def test_render_fills_holder_and_year():
    # render()는 저작권자와 연도를 채워야 한다
    text = build_catalog()["MIT"].render("Jane Doe", 2026)
    assert "Jane Doe" in text
    assert "2026" in text


def test_permissive_score_rewards_simple_answers():
    # 허용형 답변에서는 MIT가 GPL보다 점수가 높아야 한다
    answers = _permissive_answers()
    catalog = build_catalog()
    assert catalog["MIT"].score(answers) > catalog["GPL-3.0"].score(answers)


def test_copyleft_score_rewards_share_changes():
    # 공유를 원하면 GPL이 MIT보다 점수가 높아야 한다
    catalog = build_catalog()
    answers = {"share_changes": True}
    assert catalog["GPL-3.0"].score(answers) > catalog["MIT"].score(answers)


def test_recommend_returns_permissive_for_permissive_answers():
    # 허용형 답변의 1순위는 허용형 라이선스여야 한다
    results = recommend(_permissive_answers(), build_catalog())
    top = results[0][0]
    assert top.spdx_id in {"MIT", "BSD-2-Clause", "BSD-3-Clause", "Unlicense"}


def test_recommend_returns_agpl_for_network_service():
    # 소스 공개가 필요한 네트워크 서비스는 AGPL이 가장 잘 맞는다
    results = recommend(_network_answers(), build_catalog())
    assert results[0][0].spdx_id == "AGPL-3.0"


def test_subclass_calls_super_init():
    # 자식은 부모 생성자가 채운 속성을 그대로 가져야 한다
    lic = PermissiveLicense("X", "X License", ["commercial-use"], [], [],
                            "body")
    assert lic.spdx_id == "X"
    assert lic.permissions == ["commercial-use"]


def test_recommend_empty_answers():
    # 엣지: 빈 답변이어도 안 죽고 전부 순위를 매겨야 한다
    catalog = build_catalog()
    results = recommend({}, catalog)
    assert len(results) == len(catalog)


def test_score_with_none_answers_raises():
    # 엣지: None 답변은 잘못된 사용이라 예외가 나야 한다
    raised = False
    try:
        build_catalog()["MIT"].score(None)
    except (TypeError, AttributeError):
        raised = True
    assert raised


def test_render_wrong_type_year():
    # 엣지: year가 None이면 깨진 본문 대신 예외가 나야 한다
    raised = False
    try:
        build_catalog()["MIT"].render("Jane", None)
    except TypeError:
        raised = True
    assert raised
