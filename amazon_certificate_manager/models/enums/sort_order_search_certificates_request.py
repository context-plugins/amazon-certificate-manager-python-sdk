from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortOrderSearchCertificatesRequest(str, Enum):
    """Specifies the order of sorted results. Valid values are ASCENDING or DESCENDING."""

    ASCENDING = "ASCENDING"
    DESCENDING = "DESCENDING"

    __str__ = str.__str__


SortOrderSearchCertificatesRequestOrStr: TypeAlias = Annotated[
    SortOrderSearchCertificatesRequest | str, open_enum_validator(SortOrderSearchCertificatesRequest)
]
