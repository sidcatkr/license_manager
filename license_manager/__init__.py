"""license_manager: 오픈소스 라이선스를 추천해 주는 대화형 도구.

주요 클래스와 추천 함수를 여기서 다시 노출해, from license_manager
import License 처럼 바로 가져다 쓸 수 있게 한다.
"""

from license_manager.core import License, recommend
from license_manager.subclass import CopyleftLicense, PermissiveLicense

__version__ = "1.0.0"

__all__ = [
    "License",
    "PermissiveLicense",
    "CopyleftLicense",
    "recommend",
]
