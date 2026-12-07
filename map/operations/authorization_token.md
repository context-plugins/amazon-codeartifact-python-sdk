<!-- Generated file — do not edit; regenerated with the SDK. -->

# AuthorizationToken — operations

Accessor: `client.authorization_token` · Source: `amazon_codeartifact/apis/authorization_token.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.authorization_token.get_authorization_token

- **Route**: `POST /v1/authorization-token`
- **Auth**: `sigv4`
- **Signature**: `def get_authorization_token(domain: str, *, domain_owner: str | None = None, duration: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `domain`
- **Params**: `domain` — query · `domain_owner` — query `domain-owner` · `duration` — query
- **Returns (parsed)**: `GetAuthorizationTokenResult`
- **Returns (raw)**: `ApiResult[GetAuthorizationTokenResult, GetAuthorizationTokenErrorBody]`
- **Error**: `GetAuthorizationTokenErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAuthorizationTokenResult` | `amazon_codeartifact/models/get_authorization_token_result.py` |
| `GetAuthorizationTokenErrorBody` | `amazon_codeartifact/errors/get_authorization_token_error.py` |
| `ValidationException` | `amazon_codeartifact/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_codeartifact/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codeartifact/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_codeartifact/models/throttling_exception.py` |
| `InternalServerException` | `amazon_codeartifact/models/internal_server_exception.py` |

