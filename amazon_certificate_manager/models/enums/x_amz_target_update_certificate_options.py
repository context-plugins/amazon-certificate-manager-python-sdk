from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateCertificateOptions(str, Enum):
    CERTIFICATE_MANAGER_UPDATE_CERTIFICATE_OPTIONS = "CertificateManager.UpdateCertificateOptions"

    __str__ = str.__str__


XAmzTargetUpdateCertificateOptionsOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateCertificateOptions | str, open_enum_validator(XAmzTargetUpdateCertificateOptions)
]
