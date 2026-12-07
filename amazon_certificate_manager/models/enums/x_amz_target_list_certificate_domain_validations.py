from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListCertificateDomainValidations(str, Enum):
    CERTIFICATE_MANAGER_LIST_CERTIFICATE_DOMAIN_VALIDATIONS = "CertificateManager.ListCertificateDomainValidations"

    __str__ = str.__str__


XAmzTargetListCertificateDomainValidationsOrStr: TypeAlias = Annotated[
    XAmzTargetListCertificateDomainValidations | str, open_enum_validator(XAmzTargetListCertificateDomainValidations)
]
