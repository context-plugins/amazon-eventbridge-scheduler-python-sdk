<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tags — operations

Accessor: `client.tags` · Source: `amazon_eventbridge_scheduler/apis/tags.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tags.list_tags_for_resource

- **Route**: `GET /tags/{ResourceArn}`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn`
- **Returns (parsed)**: `ListTagsForResourceOutput`
- **Returns (raw)**: `ApiResult[ListTagsForResourceOutput, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTagsForResourceOutput` | `amazon_eventbridge_scheduler/models/list_tags_for_resource_output.py` |
| `ListTagsForResourceErrorBody` | `amazon_eventbridge_scheduler/errors/list_tags_for_resource_error.py` |
| `ValidationException` | `amazon_eventbridge_scheduler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_eventbridge_scheduler/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_eventbridge_scheduler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_eventbridge_scheduler/models/internal_server_exception.py` |

### client.tags.tag_resource

- **Route**: `POST /tags/{ResourceArn}`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsRequest` | `amazon_eventbridge_scheduler/models/tags_request.py` |
| `TagsRequestDict` | `amazon_eventbridge_scheduler/models/tags_request.py` |
| `TagResourceErrorBody` | `amazon_eventbridge_scheduler/errors/tag_resource_error.py` |
| `ValidationException` | `amazon_eventbridge_scheduler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_eventbridge_scheduler/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_eventbridge_scheduler/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_eventbridge_scheduler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_eventbridge_scheduler/models/internal_server_exception.py` |

### client.tags.untag_resource

- **Route**: `DELETE /tags/{ResourceArn}`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`, `tag_keys`
- **Params**: `resource_arn` — path `ResourceArn` · `tag_keys` — query `TagKeys`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResourceErrorBody` | `amazon_eventbridge_scheduler/errors/untag_resource_error.py` |
| `ValidationException` | `amazon_eventbridge_scheduler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_eventbridge_scheduler/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_eventbridge_scheduler/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_eventbridge_scheduler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_eventbridge_scheduler/models/internal_server_exception.py` |

