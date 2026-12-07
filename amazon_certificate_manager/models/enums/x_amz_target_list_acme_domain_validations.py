from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAcmeDomainValidations(str, Enum):
    CERTIFICATE_MANAGER_LIST_ACME_DOMAIN_VALIDATIONS = "CertificateManager.ListAcmeDomainValidations"

    __str__ = str.__str__


XAmzTargetListAcmeDomainValidationsOrStr: TypeAlias = Annotated[
    XAmzTargetListAcmeDomainValidations | str, open_enum_validator(XAmzTargetListAcmeDomainValidations)
]
