from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAcmeExternalAccountBinding(str, Enum):
    CERTIFICATE_MANAGER_DESCRIBE_ACME_EXTERNAL_ACCOUNT_BINDING = "CertificateManager.DescribeAcmeExternalAccountBinding"

    __str__ = str.__str__


XAmzTargetDescribeAcmeExternalAccountBindingOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAcmeExternalAccountBinding | str,
    open_enum_validator(XAmzTargetDescribeAcmeExternalAccountBinding),
]
