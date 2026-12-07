from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.certificate_key_pair_origin_acm_certificate_metadata_filter import (
    CertificateKeyPairOriginAcmCertificateMetadataFilterOrStr,
)
from .enums.export_option_acm_certificate_metadata_filter import ExportOptionAcmCertificateMetadataFilterOrStr
from .enums.managed_by_acm_certificate_metadata_filter import ManagedByAcmCertificateMetadataFilterOrStr
from .enums.renewal_status_acm_certificate_metadata_filter import RenewalStatusAcmCertificateMetadataFilterOrStr
from .enums.status_acm_certificate_metadata_filter import StatusAcmCertificateMetadataFilterOrStr
from .enums.type_acm_certificate_metadata_filter import TypeAcmCertificateMetadataFilterOrStr
from .enums.validation_method_acm_certificate_metadata_filter import ValidationMethodAcmCertificateMetadataFilterOrStr


class AcmCertificateMetadataFilter(SdkBaseModel):
    """Exactly one member is set."""

    status: Optional[StatusAcmCertificateMetadataFilterOrStr] = Field(default=UNSET, alias="Status")
    """Filter by certificate status."""

    renewal_status: Optional[RenewalStatusAcmCertificateMetadataFilterOrStr] = Field(
        default=UNSET, alias="RenewalStatus"
    )
    """Filter by certificate renewal status."""

    type_: Optional[TypeAcmCertificateMetadataFilterOrStr] = Field(default=UNSET, alias="Type")
    """Filter by certificate type."""

    in_use: Optional[bool] = Field(default=UNSET, alias="InUse")
    """Filter by whether the certificate is in use."""

    exported: Optional[bool] = Field(default=UNSET, alias="Exported")
    """Filter by whether the certificate has been exported."""

    export_option: Optional[ExportOptionAcmCertificateMetadataFilterOrStr] = Field(default=UNSET, alias="ExportOption")
    """Filter by certificate export option."""

    managed_by: Optional[ManagedByAcmCertificateMetadataFilterOrStr] = Field(default=UNSET, alias="ManagedBy")
    """Filter by the entity that manages the certificate."""

    validation_method: Optional[ValidationMethodAcmCertificateMetadataFilterOrStr] = Field(
        default=UNSET, alias="ValidationMethod"
    )
    """Filter by validation method."""

    certificate_key_pair_origin: Optional[CertificateKeyPairOriginAcmCertificateMetadataFilterOrStr] = Field(
        default=UNSET, alias="CertificateKeyPairOrigin"
    )
    """Filter by certificate key pair origin."""

    acme_endpoint_arn: Optional[str] = Field(default=UNSET, alias="AcmeEndpointArn")
    """Filter by ACME endpoint ARN."""

    acme_account_id: Optional[str] = Field(default=UNSET, alias="AcmeAccountId")
    """Filter by ACME account identifier."""


class AcmCertificateMetadataFilterDict(TypedDict):
    status: NotRequired[StatusAcmCertificateMetadataFilterOrStr]
    renewal_status: NotRequired[RenewalStatusAcmCertificateMetadataFilterOrStr]
    type_: NotRequired[TypeAcmCertificateMetadataFilterOrStr]
    in_use: NotRequired[bool]
    exported: NotRequired[bool]
    export_option: NotRequired[ExportOptionAcmCertificateMetadataFilterOrStr]
    managed_by: NotRequired[ManagedByAcmCertificateMetadataFilterOrStr]
    validation_method: NotRequired[ValidationMethodAcmCertificateMetadataFilterOrStr]
    certificate_key_pair_origin: NotRequired[CertificateKeyPairOriginAcmCertificateMetadataFilterOrStr]
    acme_endpoint_arn: NotRequired[str]
    acme_account_id: NotRequired[str]
