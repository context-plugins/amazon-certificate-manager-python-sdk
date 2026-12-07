<!-- Generated file — do not edit; regenerated with the SDK. -->

# AcmeExternalAccountBindingApi — operations

Accessor: `client.acme_external_account_binding_api` · Source: `amazon_certificate_manager/apis/acme_external_account_binding_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.acme_external_account_binding_api.create_acme_external_account_binding

- **Route**: `POST /#CreateAcmeExternalAccountBinding`
- **Auth**: `sigv4`
- **Signature**: `def create_acme_external_account_binding(x_amz_target: XAmzTargetAwsCertificateManagerAcmeExternalAccountBindingApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateAcmeExternalAccountBindingErrorBody]`
- **Error**: `CreateAcmeExternalAccountBindingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCertificateManagerAcmeExternalAccountBindingApiOrStr` | `amazon_certificate_manager/models/enums/x_amz_target_aws_certificate_manager_acme_external_account_binding_api.py` |
| `CreateAcmeExternalAccountBindingErrorBody` | `amazon_certificate_manager/errors/create_acme_external_account_binding_error.py` |

### client.acme_external_account_binding_api.delete_acme_external_account_binding

- **Route**: `POST /#DeleteAcmeExternalAccountBinding`
- **Auth**: `sigv4`
- **Signature**: `def delete_acme_external_account_binding(x_amz_target: XAmzTargetDeleteAcmeExternalAccountBindingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAcmeExternalAccountBindingErrorBody]`
- **Error**: `DeleteAcmeExternalAccountBindingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteAcmeExternalAccountBindingOrStr` | `amazon_certificate_manager/models/enums/x_amz_target_delete_acme_external_account_binding.py` |
| `DeleteAcmeExternalAccountBindingErrorBody` | `amazon_certificate_manager/errors/delete_acme_external_account_binding_error.py` |

### client.acme_external_account_binding_api.describe_acme_external_account_binding

- **Route**: `POST /#DescribeAcmeExternalAccountBinding`
- **Auth**: `sigv4`
- **Signature**: `def describe_acme_external_account_binding(x_amz_target: XAmzTargetDescribeAcmeExternalAccountBindingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAcmeExternalAccountBindingErrorBody]`
- **Error**: `DescribeAcmeExternalAccountBindingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeAcmeExternalAccountBindingOrStr` | `amazon_certificate_manager/models/enums/x_amz_target_describe_acme_external_account_binding.py` |
| `DescribeAcmeExternalAccountBindingErrorBody` | `amazon_certificate_manager/errors/describe_acme_external_account_binding_error.py` |

### client.acme_external_account_binding_api.list_acme_external_account_bindings

- **Route**: `POST /#ListAcmeExternalAccountBindings`
- **Auth**: `sigv4`
- **Signature**: `def list_acme_external_account_bindings(x_amz_target: XAmzTargetListAcmeExternalAccountBindingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAcmeExternalAccountBindingsErrorBody]`
- **Error**: `ListAcmeExternalAccountBindingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAcmeExternalAccountBindingsOrStr` | `amazon_certificate_manager/models/enums/x_amz_target_list_acme_external_account_bindings.py` |
| `ListAcmeExternalAccountBindingsErrorBody` | `amazon_certificate_manager/errors/list_acme_external_account_bindings_error.py` |

### client.acme_external_account_binding_api.revoke_acme_external_account_binding

- **Route**: `POST /#RevokeAcmeExternalAccountBinding`
- **Auth**: `sigv4`
- **Signature**: `def revoke_acme_external_account_binding(x_amz_target: XAmzTargetRevokeAcmeExternalAccountBindingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RevokeAcmeExternalAccountBindingErrorBody]`
- **Error**: `RevokeAcmeExternalAccountBindingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRevokeAcmeExternalAccountBindingOrStr` | `amazon_certificate_manager/models/enums/x_amz_target_revoke_acme_external_account_binding.py` |
| `RevokeAcmeExternalAccountBindingErrorBody` | `amazon_certificate_manager/errors/revoke_acme_external_account_binding_error.py` |

