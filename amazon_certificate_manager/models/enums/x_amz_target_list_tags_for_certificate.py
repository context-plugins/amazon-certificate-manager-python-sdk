from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTagsForCertificate(str, Enum):
    CERTIFICATE_MANAGER_LIST_TAGS_FOR_CERTIFICATE = "CertificateManager.ListTagsForCertificate"

    __str__ = str.__str__


XAmzTargetListTagsForCertificateOrStr: TypeAlias = Annotated[
    XAmzTargetListTagsForCertificate | str, open_enum_validator(XAmzTargetListTagsForCertificate)
]
