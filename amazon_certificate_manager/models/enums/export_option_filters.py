from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExportOptionFilters(str, Enum):
    """Specify ENABLED or DISABLED to identify certificates that can be exported."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


ExportOptionFiltersOrStr: TypeAlias = Annotated[ExportOptionFilters | str, open_enum_validator(ExportOptionFilters)]
