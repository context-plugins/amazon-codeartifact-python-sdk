<!-- Generated file — do not edit; regenerated with the SDK. -->

# Untag — operations

Accessor: `client.untag` · Source: `amazon_codeartifact/apis/untag.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.untag.untag_resource

- **Route**: `POST /v1/untag`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(resource_arn: str, *, body: V1UntagRequest | V1UntagRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — query `resourceArn` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1UntagRequest` | `amazon_codeartifact/models/v1_untag_request.py` |
| `V1UntagRequestDict` | `amazon_codeartifact/models/v1_untag_request.py` |
| `UntagResourceErrorBody` | `amazon_codeartifact/errors/untag_resource_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |

