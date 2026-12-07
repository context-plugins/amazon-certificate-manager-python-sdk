from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAcmeExternalAccountBindings(str, Enum):
    CERTIFICATE_MANAGER_LIST_ACME_EXTERNAL_ACCOUNT_BINDINGS = "CertificateManager.ListAcmeExternalAccountBindings"

    __str__ = str.__str__


XAmzTargetListAcmeExternalAccountBindingsOrStr: TypeAlias = Annotated[
    XAmzTargetListAcmeExternalAccountBindings | str, open_enum_validator(XAmzTargetListAcmeExternalAccountBindings)
]
