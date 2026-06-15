"""라이선스 데이터와 보조 함수.

라이선스 데이터(LICENSE_DATA), 데이터를 License 객체로 바꿔 주는
build_catalog(), 그리고 CLI가 쓰는 입출력 보조 함수를 모아 둔다.
"""

from license_manager.core import License
from license_manager.subclass import CopyleftLicense, PermissiveLicense

# ---------------------------------------------------------------------------
# 라이센스 원문 템플릿.
# 짧은 라이선스는 전문을, 긴 라이선스는 표준 고지문과 원문 링크를 담는다.
# {holder}/{year}는 License.render()에서 채워진다.
# ---------------------------------------------------------------------------

_MIT_BODY = """MIT License

Copyright (c) {year} {holder}

Permission is hereby granted, free of charge, to any person obtaining a
copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

The above copyright notice and this permission notice shall be included
in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS
OR IMPLIED. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE
FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY ARISING FROM THE SOFTWARE.
"""

_BSD2_BODY = """BSD 2-Clause License

Copyright (c) {year} {holder}

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1. Redistributions of source code must retain the above copyright
   notice, this list of conditions and the following disclaimer.
2. Redistributions in binary form must reproduce the above copyright
   notice, this list of conditions and the following disclaimer in the
   documentation and/or other materials provided with the distribution.

THIS SOFTWARE IS PROVIDED "AS IS" AND ANY WARRANTIES ARE DISCLAIMED. IN
NO EVENT SHALL THE COPYRIGHT HOLDER BE LIABLE FOR ANY DAMAGES ARISING
FROM THE USE OF THIS SOFTWARE.
"""

_BSD3_BODY = """BSD 3-Clause License

Copyright (c) {year} {holder}

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

1. Redistributions of source code must retain the above copyright
   notice, this list of conditions and the following disclaimer.
2. Redistributions in binary form must reproduce the above copyright
   notice, this list of conditions and the following disclaimer in the
   documentation and/or other materials provided with the distribution.
3. Neither the name of the copyright holder nor the names of its
   contributors may be used to endorse or promote products derived from
   this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED "AS IS" AND ANY WARRANTIES ARE DISCLAIMED. IN
NO EVENT SHALL THE COPYRIGHT HOLDER BE LIABLE FOR ANY DAMAGES ARISING
FROM THE USE OF THIS SOFTWARE.
"""

_UNLICENSE_BODY = """\
This is free and unencumbered software released into the public domain.

Anyone is free to copy, modify, publish, use, compile, sell, or
distribute this software, either in source code form or as a compiled
binary, for any purpose, commercial or non-commercial, and by any
means.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND. For more
information, please refer to <https://unlicense.org/>
"""

_APACHE_BODY = """Apache License 2.0

Copyright (c) {year} {holder}

Licensed under the Apache License, Version 2.0 (the "License"); you may
not use this file except in compliance with the License. You may obtain
a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND. See the License for the
specific language governing permissions and limitations.
"""

_MPL_BODY = """Mozilla Public License 2.0

Copyright (c) {year} {holder}

This Source Code Form is subject to the terms of the Mozilla Public
License, v. 2.0. If a copy of the MPL was not distributed with this
file, You can obtain one at https://mozilla.org/MPL/2.0/.

The full license text is available at the URL above.
"""

_LGPL_BODY = """GNU Lesser General Public License v3.0

Copyright (c) {year} {holder}

This library is free software: you can redistribute it and/or modify it
under the terms of the GNU Lesser General Public License as published by
the Free Software Foundation, either version 3 of the License, or (at
your option) any later version.

You should have received a copy of the GNU Lesser General Public License
along with this library. If not, see <https://www.gnu.org/licenses/>.
"""

_GPL_BODY = """GNU General Public License v3.0

Copyright (c) {year} {holder}

This program is free software: you can redistribute it and/or modify it
under the terms of the GNU General Public License as published by the
Free Software Foundation, either version 3 of the License, or (at your
option) any later version.

You should have received a copy of the GNU General Public License along
with this program. If not, see <https://www.gnu.org/licenses/>.
"""

_AGPL_BODY = """GNU Affero General Public License v3.0

Copyright (c) {year} {holder}

This program is free software: you can redistribute it and/or modify it
under the terms of the GNU Affero General Public License as published by
the Free Software Foundation, either version 3 of the License, or (at
your option) any later version. If you run a modified version on a
network server, you must offer its source to the server's users.

You should have received a copy of the GNU Affero General Public License
along with this program. If not, see <https://www.gnu.org/licenses/>.
"""

# ---------------------------------------------------------------------------
# 라이선스 데이터.
# SPDX id -> 계열, 태그, 계열별 추가 값, 원문 템플릿.
# 태그 이름은 choosealicense.com 용어를 따른다.
# ---------------------------------------------------------------------------

LICENSE_DATA = {
    "MIT": {
        "name": "MIT License",
        "family": "permissive",
        "permissions": ["commercial-use", "modification",
                        "distribution", "private-use"],
        "conditions": ["include-copyright"],
        "limitations": ["liability", "warranty"],
        "patent_grant": False,
        "body_template": _MIT_BODY,
    },
    "BSD-2-Clause": {
        "name": "BSD 2-Clause License",
        "family": "permissive",
        "permissions": ["commercial-use", "modification",
                        "distribution", "private-use"],
        "conditions": ["include-copyright"],
        "limitations": ["liability", "warranty"],
        "patent_grant": False,
        "body_template": _BSD2_BODY,
    },
    "BSD-3-Clause": {
        "name": "BSD 3-Clause License",
        "family": "permissive",
        "permissions": ["commercial-use", "modification",
                        "distribution", "private-use"],
        "conditions": ["include-copyright"],
        "limitations": ["liability", "warranty"],
        "patent_grant": False,
        "body_template": _BSD3_BODY,
    },
    "Apache-2.0": {
        "name": "Apache License 2.0",
        "family": "permissive",
        "permissions": ["commercial-use", "modification", "distribution",
                        "private-use", "patent-use"],
        "conditions": ["include-copyright", "document-changes"],
        "limitations": ["liability", "warranty", "trademark-use"],
        "patent_grant": True,
        "body_template": _APACHE_BODY,
    },
    "Unlicense": {
        "name": "The Unlicense",
        "family": "permissive",
        "permissions": ["commercial-use", "modification",
                        "distribution", "private-use"],
        "conditions": [],
        "limitations": ["liability", "warranty"],
        "patent_grant": False,
        "body_template": _UNLICENSE_BODY,
    },
    "MPL-2.0": {
        "name": "Mozilla Public License 2.0",
        "family": "copyleft",
        "permissions": ["commercial-use", "modification", "distribution",
                        "private-use", "patent-use"],
        "conditions": ["disclose-source", "include-copyright"],
        "limitations": ["liability", "warranty", "trademark-use"],
        "copyleft_scope": "weak",
        "body_template": _MPL_BODY,
    },
    "LGPL-3.0": {
        "name": "GNU Lesser General Public License v3.0",
        "family": "copyleft",
        "permissions": ["commercial-use", "modification", "distribution",
                        "private-use", "patent-use"],
        "conditions": ["disclose-source", "include-copyright",
                       "document-changes", "same-license"],
        "limitations": ["liability"],
        "copyleft_scope": "weak",
        "body_template": _LGPL_BODY,
    },
    "GPL-3.0": {
        "name": "GNU General Public License v3.0",
        "family": "copyleft",
        "permissions": ["commercial-use", "modification", "distribution",
                        "private-use", "patent-use"],
        "conditions": ["disclose-source", "include-copyright",
                       "document-changes", "same-license"],
        "limitations": ["liability"],
        "copyleft_scope": "strong",
        "body_template": _GPL_BODY,
    },
    "AGPL-3.0": {
        "name": "GNU Affero General Public License v3.0",
        "family": "copyleft",
        "permissions": ["commercial-use", "modification", "distribution",
                        "private-use", "patent-use"],
        "conditions": ["disclose-source", "network-use-disclose",
                       "include-copyright", "document-changes",
                       "same-license"],
        "limitations": ["liability"],
        "copyleft_scope": "network",
        "body_template": _AGPL_BODY,
    },
}


def build_catalog():
    """LICENSE_DATA로부터 지원 라이선스 카탈로그를 만든다.

    :return: SPDX id -> License(자식 클래스) 객체 딕셔너리.
    """
    catalog = {}
    for spdx_id, data in LICENSE_DATA.items():
        # 계열에 맞는 자식 클래스를 골라 만든다
        if data["family"] == "permissive":
            license_obj = PermissiveLicense(
                spdx_id, data["name"], data["permissions"],
                data["conditions"], data["limitations"],
                data["body_template"],
                patent_grant=data.get("patent_grant", False))
        else:
            license_obj = CopyleftLicense(
                spdx_id, data["name"], data["permissions"],
                data["conditions"], data["limitations"],
                data["body_template"],
                copyleft_scope=data.get("copyleft_scope", "strong"))
        catalog[spdx_id] = license_obj
    return catalog


def _normalize(text):
    """대소문자 구분 없이 비교할 수 있게 식별자를 다듬는다.

    :param text: 사용자가 입력한 식별자.
    :return: 공백을 없애고 대문자로 바꾼 식별자.

    >>> _normalize('  mit ')
    'MIT'
    >>> _normalize('gpl-3.0')
    'GPL-3.0'
    """
    return text.strip().upper()


def find_license(catalog, spdx_id):
    """SPDX id로 라이선스를 찾는다(대소문자 무시).

    :param catalog: build_catalog()가 만든 카탈로그.
    :param spdx_id: 사용자가 입력한 SPDX id.
    :return: 찾은 License, 없으면 None.

    >>> find_license(build_catalog(), 'mit').spdx_id
    'MIT'
    """
    target = _normalize(spdx_id)
    for key, license_obj in catalog.items():
        if _normalize(key) == target:  # 양쪽을 같은 형태로 맞춰 비교
            return license_obj
    return None


def ask_yes_no(question):
    """예/아니오 질문을 하고 답을 불리언으로 돌려준다.

    :param question: 사용자에게 보여 줄 질문 문구.
    :return: 'y'/'yes'면 True, 아니면 False.
    """
    answer = input(f"{question} [y/N]: ").strip().lower()
    return answer in ("y", "yes")


def format_score_table(results):
    """순위 결과를 보기 좋은 문자열로 만든다.

    :param results: (License, 점수) 튜플 목록(점수 높은 순).
    :return: 한 줄에 라이선스 하나씩 담은 문자열.
    """
    lines = []
    for license_obj, score in results:
        # 점수와 라이센스 id, 이름을 한줄로
        lines.append(f"  {score}  {license_obj.spdx_id} - "
                     f"{license_obj.name}")
    return "\n".join(lines)
