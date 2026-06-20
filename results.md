# 실행 결과

- 학번 202620884 / 이름 이정민
- 환경: macOS, Python 3.9.13, 새 가상환경(.venv)

아래는 직접 돌려 본 결과를 그대로 붙인 것입니다.

## pip install .

```text
$ python3 -m venv .venv
$ source .venv/bin/activate
$ pip install .
...
Successfully built license_manager
Successfully installed license_manager-1.0.0

$ python -c "import license_manager; print(license_manager.__version__)"
1.0.0
```

## pycodestyle

```text
$ pycodestyle license_manager/
$
```

아무것도 안 찍히면 경고 0건입니다.

## pytest

```text
$ pytest -v
platform darwin -- Python 3.9.13, pytest-8.4.2
collected 14 items

tests/test_core.py::test_license_summary_lists_permissions PASSED
tests/test_core.py::test_render_fills_holder_and_year PASSED
tests/test_core.py::test_permissive_score_rewards_simple_answers PASSED
tests/test_core.py::test_copyleft_score_rewards_share_changes PASSED
tests/test_core.py::test_recommend_returns_permissive_for_permissive_answers PASSED
tests/test_core.py::test_recommend_returns_agpl_for_network_service PASSED
tests/test_core.py::test_subclass_calls_super_init PASSED
tests/test_core.py::test_recommend_empty_answers PASSED
tests/test_core.py::test_score_with_none_answers_raises PASSED
tests/test_core.py::test_render_wrong_type_year PASSED
tests/test_utils.py::test_build_catalog_has_all_nine_licenses PASSED
tests/test_utils.py::test_build_catalog_uses_correct_subclass PASSED
tests/test_utils.py::test_find_license_is_case_insensitive PASSED
tests/test_utils.py::test_find_license_unknown_returns_none PASSED

============================== 14 passed ==============================
```

정상 5개 + 엣지 케이스(빈 입력 / None / 잘못된 타입 / 없는 id)까지 14개가
모두 통과합니다.

## doctest

```text
$ python -m doctest license_manager/utils.py -v
...
3 passed and 0 failed.
```

## 추천 실행 예시

```text
$ python -m license_manager
# 1번을 고르고 (상업적 이용 O, 단순함 O) 로 답하면
Recommended license: MIT License (MIT)

# 1번을 고르고 (파생물 공개 O, 네트워크 서비스 O) 로 답하면
Recommended license: GNU Affero General Public License v3.0 (AGPL-3.0)
```
