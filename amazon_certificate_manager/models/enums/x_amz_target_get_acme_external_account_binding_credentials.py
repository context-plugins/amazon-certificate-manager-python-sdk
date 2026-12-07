from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAcmeExternalAccountBindingCredentials(str, Enum):
    CERTIFICATE_MANAGER_GET_ACME_EXTERNAL_ACCOUNT_BINDING_CREDENTIALS = "CertificateManager.GetAcmeExternalAccountBindingCredentials"

    __str__ = str.__str__


XAmzTargetGetAcmeExternalAccountBindingCredentialsOrStr: TypeAlias = Annotated[
    XAmzTargetGetAcmeExternalAccountBindingCredentials | str,
    open_enum_validator(XAmzTargetGetAcmeExternalAccountBindingCredentials),
]
