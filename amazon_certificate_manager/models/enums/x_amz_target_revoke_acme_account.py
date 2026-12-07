from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRevokeAcmeAccount(str, Enum):
    CERTIFICATE_MANAGER_REVOKE_ACME_ACCOUNT = "CertificateManager.RevokeAcmeAccount"

    __str__ = str.__str__


XAmzTargetRevokeAcmeAccountOrStr: TypeAlias = Annotated[
    XAmzTargetRevokeAcmeAccount | str, open_enum_validator(XAmzTargetRevokeAcmeAccount)
]
