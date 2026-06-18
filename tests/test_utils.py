"""데이터셋, 카탈로그 생성, 보조 함수 테스트."""

from license_manager.subclass import CopyleftLicense, PermissiveLicense
from license_manager.utils import build_catalog, find_license


def test_build_catalog_has_all_nine_licenses():
    # 데이터에는 라이선스가 정확히 9개 있어야 한다
    catalog = build_catalog()
    assert len(catalog) == 9
    assert "MIT" in catalog
    assert "AGPL-3.0" in catalog


def test_build_catalog_uses_correct_subclass():
    # 계열에 맞는 자식 클래스로 만들어져야 한다
    catalog = build_catalog()
    assert type(catalog["MIT"]) is PermissiveLicense
    assert type(catalog["GPL-3.0"]) is CopyleftLicense


def test_find_license_is_case_insensitive():
    # 대소문자와 앞뒤 공백을 무시하고 찾아야 한다
    catalog = build_catalog()
    assert find_license(catalog, " mit ").spdx_id == "MIT"


def test_find_license_unknown_returns_none():
    # 엣지: 없는 id면 예외 대신 None을 돌려줘야 한다
    catalog = build_catalog()
    assert find_license(catalog, "NOT-A-LICENSE") is None
