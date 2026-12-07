from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAcmeDomainValidation(str, Enum):
    CERTIFICATE_MANAGER_DESCRIBE_ACME_DOMAIN_VALIDATION = "CertificateManager.DescribeAcmeDomainValidation"

    __str__ = str.__str__


XAmzTargetDescribeAcmeDomainValidationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAcmeDomainValidation | str, open_enum_validator(XAmzTargetDescribeAcmeDomainValidation)
]
