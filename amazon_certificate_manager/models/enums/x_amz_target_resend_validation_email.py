from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetResendValidationEmail(str, Enum):
    CERTIFICATE_MANAGER_RESEND_VALIDATION_EMAIL = "CertificateManager.ResendValidationEmail"

    __str__ = str.__str__


XAmzTargetResendValidationEmailOrStr: TypeAlias = Annotated[
    XAmzTargetResendValidationEmail | str, open_enum_validator(XAmzTargetResendValidationEmail)
]
