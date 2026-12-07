from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RenewalStatusRenewalSummary(str, Enum):
    """The status of ACM's managed renewal of the certificate."""

    PENDING_AUTO_RENEWAL = "PENDING_AUTO_RENEWAL"
    PENDING_VALIDATION = "PENDING_VALIDATION"
    SUCCESS = "SUCCESS"
    FAILED = "FAILED"

    __str__ = str.__str__


RenewalStatusRenewalSummaryOrStr: TypeAlias = Annotated[
    RenewalStatusRenewalSummary | str, open_enum_validator(RenewalStatusRenewalSummary)
]
