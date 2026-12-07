from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutAccountConfiguration(str, Enum):
    CERTIFICATE_MANAGER_PUT_ACCOUNT_CONFIGURATION = "CertificateManager.PutAccountConfiguration"

    __str__ = str.__str__


XAmzTargetPutAccountConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetPutAccountConfiguration | str, open_enum_validator(XAmzTargetPutAccountConfiguration)
]
