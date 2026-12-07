from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExportOptionCertificateSummary(str, Enum):
    """Indicates if export is enabled for the certificate."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


ExportOptionCertificateSummaryOrStr: TypeAlias = Annotated[
    ExportOptionCertificateSummary | str, open_enum_validator(ExportOptionCertificateSummary)
]
