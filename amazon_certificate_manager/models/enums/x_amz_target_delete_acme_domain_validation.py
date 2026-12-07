from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteAcmeDomainValidation(str, Enum):
    CERTIFICATE_MANAGER_DELETE_ACME_DOMAIN_VALIDATION = "CertificateManager.DeleteAcmeDomainValidation"

    __str__ = str.__str__


XAmzTargetDeleteAcmeDomainValidationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteAcmeDomainValidation | str, open_enum_validator(XAmzTargetDeleteAcmeDomainValidation)
]
