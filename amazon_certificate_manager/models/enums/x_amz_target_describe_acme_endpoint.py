from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAcmeEndpoint(str, Enum):
    CERTIFICATE_MANAGER_DESCRIBE_ACME_ENDPOINT = "CertificateManager.DescribeAcmeEndpoint"

    __str__ = str.__str__


XAmzTargetDescribeAcmeEndpointOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAcmeEndpoint | str, open_enum_validator(XAmzTargetDescribeAcmeEndpoint)
]
