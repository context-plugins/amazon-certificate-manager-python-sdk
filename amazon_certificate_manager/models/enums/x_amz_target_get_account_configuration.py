from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAccountConfiguration(str, Enum):
    CERTIFICATE_MANAGER_GET_ACCOUNT_CONFIGURATION = "CertificateManager.GetAccountConfiguration"

    __str__ = str.__str__


XAmzTargetGetAccountConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetGetAccountConfiguration | str, open_enum_validator(XAmzTargetGetAccountConfiguration)
]
