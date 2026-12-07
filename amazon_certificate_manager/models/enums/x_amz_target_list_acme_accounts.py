from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAcmeAccounts(str, Enum):
    CERTIFICATE_MANAGER_LIST_ACME_ACCOUNTS = "CertificateManager.ListAcmeAccounts"

    __str__ = str.__str__


XAmzTargetListAcmeAccountsOrStr: TypeAlias = Annotated[
    XAmzTargetListAcmeAccounts | str, open_enum_validator(XAmzTargetListAcmeAccounts)
]
