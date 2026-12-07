from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRemoveTagsFromCertificate(str, Enum):
    CERTIFICATE_MANAGER_REMOVE_TAGS_FROM_CERTIFICATE = "CertificateManager.RemoveTagsFromCertificate"

    __str__ = str.__str__


XAmzTargetRemoveTagsFromCertificateOrStr: TypeAlias = Annotated[
    XAmzTargetRemoveTagsFromCertificate | str, open_enum_validator(XAmzTargetRemoveTagsFromCertificate)
]
