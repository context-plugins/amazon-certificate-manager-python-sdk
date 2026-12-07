from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRevokeAcmeExternalAccountBinding(str, Enum):
    CERTIFICATE_MANAGER_REVOKE_ACME_EXTERNAL_ACCOUNT_BINDING = "CertificateManager.RevokeAcmeExternalAccountBinding"

    __str__ = str.__str__


XAmzTargetRevokeAcmeExternalAccountBindingOrStr: TypeAlias = Annotated[
    XAmzTargetRevokeAcmeExternalAccountBinding | str, open_enum_validator(XAmzTargetRevokeAcmeExternalAccountBinding)
]
