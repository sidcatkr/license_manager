"""명령줄 인터페이스.

메뉴를 보여 주고, 사용자가 고른 번호에 해당하는 기능을 실행한다.
추천/목록/요약/생성/비교 다섯 가지를 input()과 print()로만 처리한다.
"""

from license_manager.core import recommend
from license_manager.utils import (
    ask_yes_no,
    build_catalog,
    find_license,
    format_score_table,
)

# 질문 하나하나가 score()에서 쓰는 답변 키 하나에 대응된다
QUESTIONS = [
    ("allow_commercial",
     "Allow use in closed-source or commercial products?"),
    ("share_changes",
     "Require anyone who modifies your code to open-source it?"),
    ("is_network_service",
     "Is your software mainly offered as a network service or SaaS?"),
    ("needs_patent_grant",
     "Do you need an explicit patent grant from contributors?"),
    ("wants_simple",
     "Do you prefer the simplest, shortest license possible?"),
]

# 화면에 보여 줄 메뉴
MENU = """
=== license_manager ===
1) Recommend a license
2) List supported licenses
3) Show a license summary
4) Generate a LICENSE text
5) Compare two licenses
0) Quit"""


def do_recommend():
    """질문에 답을 받아 가장 잘 맞는 라이선스를 추천한다."""
    catalog = build_catalog()
    answers = {}
    for key, text in QUESTIONS:
        answers[key] = ask_yes_no(text)  # 한 질문씩 물어본다
    results = recommend(answers, catalog)  # 카탈로그에 순위를 매긴다
    top = results[0][0]                    # 1순위 라이선스
    print(f"\nRecommended license: {top.name} ({top.spdx_id})")
    print(top.summary())
    if len(results) > 1:
        runner = results[1][0]             # 2순위도 같이 보여 준다
        print(f"\nRunner-up: {runner.name} ({runner.spdx_id})")
    print("\nAll scores (high is better):")
    print(format_score_table(results))


def do_list():
    """지원하는 라이선스를 계열과 함께 모두 출력한다."""
    catalog = build_catalog()
    for spdx_id, license_obj in catalog.items():
        print(f"  {spdx_id} - {license_obj.name} [{license_obj.family}]")


def do_summary():
    """사용자가 입력한 라이선스의 태그 요약을 보여 준다."""
    spdx_id = input("SPDX id (e.g. MIT): ")
    license_obj = find_license(build_catalog(), spdx_id)
    if license_obj is None:  # 못찾으면 안내 후 돌아간다
        print("No such license.")
        return
    print(license_obj.summary())


def do_generate():
    """입력받은 정보로 LICENSE 본문을 만들어 화면에 출력한다."""
    spdx_id = input("SPDX id (e.g. MIT): ")
    license_obj = find_license(build_catalog(), spdx_id)
    if license_obj is None:
        print("No such license.")
        return
    holder = input("Copyright holder: ")
    year = input("Year: ")
    print()
    print(license_obj.render(holder, year))


def do_compare():
    """두 라이선스의 요약을 위아래로 보여 준다."""
    catalog = build_catalog()
    first = find_license(catalog, input("First SPDX id: "))
    second = find_license(catalog, input("Second SPDX id: "))
    if first is None or second is None:
        print("Please check the license ids.")
        return
    print(first.summary())
    print()
    print(second.summary())


def main():
    """메뉴를 반복해서 보여 주고 고른 기능을 실행한다."""
    while True:
        print(MENU)
        choice = input("Select a number: ").strip()
        if choice == "0":
            print("Bye.")
            break
        elif choice == "1":
            do_recommend()
        elif choice == "2":
            do_list()
        elif choice == "3":
            do_summary()
        elif choice == "4":
            do_generate()
        elif choice == "5":
            do_compare()
        else:
            print("Please choose a number from 0 to 5.")


if __name__ == "__main__":
    main()
