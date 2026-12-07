from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.extended_key_usage_x509_attribute_filter import ExtendedKeyUsageX509AttributeFilterOrStr
from .enums.key_algorithm_x509_attribute_filter import KeyAlgorithmX509AttributeFilterOrStr
from .enums.key_usage_x509_attribute_filter import KeyUsageX509AttributeFilterOrStr
from .subject_alternative_name_filter import SubjectAlternativeNameFilter, SubjectAlternativeNameFilterDict
from .subject_filter import SubjectFilter, SubjectFilterDict
from .timestamp_range import TimestampRange, TimestampRangeDict


class X509AttributeFilter(SdkBaseModel):
    """Exactly one member is set."""

    subject: Optional[SubjectFilter] = Field(default=UNSET, alias="Subject")
    """Exactly one member is set."""

    subject_alternative_name: Optional[SubjectAlternativeNameFilter] = Field(
        default=UNSET, alias="SubjectAlternativeName"
    )
    """Exactly one member is set."""

    extended_key_usage: Optional[ExtendedKeyUsageX509AttributeFilterOrStr] = Field(
        default=UNSET, alias="ExtendedKeyUsage"
    )
    """Filter by extended key usage."""

    key_usage: Optional[KeyUsageX509AttributeFilterOrStr] = Field(default=UNSET, alias="KeyUsage")
    """Filter by key usage."""

    key_algorithm: Optional[KeyAlgorithmX509AttributeFilterOrStr] = Field(default=UNSET, alias="KeyAlgorithm")
    """Filter by key algorithm."""

    serial_number: Optional[str] = Field(default=UNSET, alias="SerialNumber")
    """Filter by serial number."""

    not_after: Optional[TimestampRange] = Field(default=UNSET, alias="NotAfter")
    not_before: Optional[TimestampRange] = Field(default=UNSET, alias="NotBefore")


class X509AttributeFilterDict(TypedDict):
    subject: NotRequired[SubjectFilterDict]
    subject_alternative_name: NotRequired[SubjectAlternativeNameFilterDict]
    extended_key_usage: NotRequired[ExtendedKeyUsageX509AttributeFilterOrStr]
    key_usage: NotRequired[KeyUsageX509AttributeFilterOrStr]
    key_algorithm: NotRequired[KeyAlgorithmX509AttributeFilterOrStr]
    serial_number: NotRequired[str]
    not_after: NotRequired[TimestampRangeDict]
    not_before: NotRequired[TimestampRangeDict]
