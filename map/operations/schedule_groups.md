<!-- Generated file — do not edit; regenerated with the SDK. -->

# ScheduleGroups — operations

Accessor: `client.schedule_groups` · Source: `amazon_eventbridge_scheduler/apis/schedule_groups.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.schedule_groups.create_schedule_group

- **Route**: `POST /schedule-groups/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def create_schedule_group(name: str, *, body: ScheduleGroupsRequest | ScheduleGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `CreateScheduleGroupOutput`
- **Returns (raw)**: `ApiResult[CreateScheduleGroupOutput, CreateScheduleGroupErrorBody]`
- **Error**: `CreateScheduleGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ScheduleGroupsRequest` | `amazon_eventbridge_scheduler/models/schedule_groups_request.py` |
| `ScheduleGroupsRequestDict` | `amazon_eventbridge_scheduler/models/schedule_groups_request.py` |
| `CreateScheduleGroupOutput` | `amazon_eventbridge_scheduler/models/create_schedule_group_output.py` |
| `CreateScheduleGroupErrorBody` | `amazon_eventbridge_scheduler/errors/create_schedule_group_error.py` |
| `ValidationException` | `amazon_eventbridge_scheduler/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_eventbridge_scheduler/models/service_quota_exceeded_exception.py` |
| `ConflictException` | `amazon_eventbridge_scheduler/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_eventbridge_scheduler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_eventbridge_scheduler/models/internal_server_exception.py` |

### client.schedule_groups.delete_schedule_group

- **Route**: `DELETE /schedule-groups/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def delete_schedule_group(name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `client_token` — query `clientToken`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteScheduleGroupErrorBody]`
- **Error**: `DeleteScheduleGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteScheduleGroupErrorBody` | `amazon_eventbridge_scheduler/errors/delete_schedule_group_error.py` |
| `ValidationException` | `amazon_eventbridge_scheduler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_eventbridge_scheduler/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_eventbridge_scheduler/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_eventbridge_scheduler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_eventbridge_scheduler/models/internal_server_exception.py` |

### client.schedule_groups.get_schedule_group

- **Route**: `GET /schedule-groups/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def get_schedule_group(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name`
- **Returns (parsed)**: `GetScheduleGroupOutput`
- **Returns (raw)**: `ApiResult[GetScheduleGroupOutput, GetScheduleGroupErrorBody]`
- **Error**: `GetScheduleGroupErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetScheduleGroupOutput` | `amazon_eventbridge_scheduler/models/get_schedule_group_output.py` |
| `GetScheduleGroupErrorBody` | `amazon_eventbridge_scheduler/errors/get_schedule_group_error.py` |
| `ValidationException` | `amazon_eventbridge_scheduler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_eventbridge_scheduler/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_eventbridge_scheduler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_eventbridge_scheduler/models/internal_server_exception.py` |

### client.schedule_groups.list_schedule_groups

- **Route**: `GET /schedule-groups`
- **Auth**: `sigv4`
- **Signature**: `def list_schedule_groups(*, name_prefix: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `name_prefix` — query `NamePrefix` · `next_token` — query `NextToken` · `max_results` — query `MaxResults`
- **Returns (parsed)**: `ListScheduleGroupsOutput`
- **Returns (raw)**: `ApiResult[ListScheduleGroupsOutput, ListScheduleGroupsErrorBody]`
- **Error**: `ListScheduleGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListScheduleGroupsOutput` | `amazon_eventbridge_scheduler/models/list_schedule_groups_output.py` |
| `ListScheduleGroupsErrorBody` | `amazon_eventbridge_scheduler/errors/list_schedule_groups_error.py` |
| `ValidationException` | `amazon_eventbridge_scheduler/models/validation_exception.py` |
| `ThrottlingException` | `amazon_eventbridge_scheduler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_eventbridge_scheduler/models/internal_server_exception.py` |

