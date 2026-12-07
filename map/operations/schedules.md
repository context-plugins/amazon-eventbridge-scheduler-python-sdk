<!-- Generated file — do not edit; regenerated with the SDK. -->

# Schedules — operations

Accessor: `client.schedules` · Source: `amazon_eventbridge_scheduler/apis/schedules.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.schedules.create_schedule

- **Route**: `POST /schedules/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def create_schedule(name: str, *, body: SchedulesRequest | SchedulesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `CreateScheduleOutput`
- **Returns (raw)**: `ApiResult[CreateScheduleOutput, CreateScheduleErrorBody]`
- **Error**: `CreateScheduleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SchedulesRequest` | `amazon_eventbridge_scheduler/models/schedules_request.py` |
| `SchedulesRequestDict` | `amazon_eventbridge_scheduler/models/schedules_request.py` |
| `CreateScheduleOutput` | `amazon_eventbridge_scheduler/models/create_schedule_output.py` |
| `CreateScheduleErrorBody` | `amazon_eventbridge_scheduler/errors/create_schedule_error.py` |
| `ValidationException` | `amazon_eventbridge_scheduler/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_eventbridge_scheduler/models/service_quota_exceeded_exception.py` |
| `ResourceNotFoundException` | `amazon_eventbridge_scheduler/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_eventbridge_scheduler/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_eventbridge_scheduler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_eventbridge_scheduler/models/internal_server_exception.py` |

### client.schedules.delete_schedule

- **Route**: `DELETE /schedules/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def delete_schedule(name: str, *, group_name: str | None = None, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `group_name` — query `groupName` · `client_token` — query `clientToken`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteScheduleErrorBody]`
- **Error**: `DeleteScheduleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteScheduleErrorBody` | `amazon_eventbridge_scheduler/errors/delete_schedule_error.py` |
| `ValidationException` | `amazon_eventbridge_scheduler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_eventbridge_scheduler/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_eventbridge_scheduler/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_eventbridge_scheduler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_eventbridge_scheduler/models/internal_server_exception.py` |

### client.schedules.get_schedule

- **Route**: `GET /schedules/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def get_schedule(name: str, *, group_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `group_name` — query `groupName`
- **Returns (parsed)**: `GetScheduleOutput`
- **Returns (raw)**: `ApiResult[GetScheduleOutput, GetScheduleErrorBody]`
- **Error**: `GetScheduleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetScheduleOutput` | `amazon_eventbridge_scheduler/models/get_schedule_output.py` |
| `GetScheduleErrorBody` | `amazon_eventbridge_scheduler/errors/get_schedule_error.py` |
| `ValidationException` | `amazon_eventbridge_scheduler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_eventbridge_scheduler/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_eventbridge_scheduler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_eventbridge_scheduler/models/internal_server_exception.py` |

### client.schedules.list_schedules

- **Route**: `GET /schedules`
- **Auth**: `sigv4`
- **Signature**: `def list_schedules(*, schedule_group: str | None = None, name_prefix: str | None = None, state: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `schedule_group` — query `ScheduleGroup` · `name_prefix` — query `NamePrefix` · `state` — query `State` · `next_token` — query `NextToken` · `max_results` — query `MaxResults`
- **Returns (parsed)**: `ListSchedulesOutput`
- **Returns (raw)**: `ApiResult[ListSchedulesOutput, ListSchedulesErrorBody]`
- **Error**: `ListSchedulesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSchedulesOutput` | `amazon_eventbridge_scheduler/models/list_schedules_output.py` |
| `ListSchedulesErrorBody` | `amazon_eventbridge_scheduler/errors/list_schedules_error.py` |
| `ValidationException` | `amazon_eventbridge_scheduler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_eventbridge_scheduler/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_eventbridge_scheduler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_eventbridge_scheduler/models/internal_server_exception.py` |

### client.schedules.update_schedule

- **Route**: `PUT /schedules/{Name}`
- **Auth**: `sigv4`
- **Signature**: `def update_schedule(name: str, *, body: SchedulesRequestUpdateSchedule | SchedulesRequestUpdateScheduleDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path `Name` · `body` — JSON body
- **Returns (parsed)**: `UpdateScheduleOutput`
- **Returns (raw)**: `ApiResult[UpdateScheduleOutput, UpdateScheduleErrorBody]`
- **Error**: `UpdateScheduleErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SchedulesRequestUpdateSchedule` | `amazon_eventbridge_scheduler/models/schedules_request_update_schedule.py` |
| `SchedulesRequestUpdateScheduleDict` | `amazon_eventbridge_scheduler/models/schedules_request_update_schedule.py` |
| `UpdateScheduleOutput` | `amazon_eventbridge_scheduler/models/update_schedule_output.py` |
| `UpdateScheduleErrorBody` | `amazon_eventbridge_scheduler/errors/update_schedule_error.py` |
| `ValidationException` | `amazon_eventbridge_scheduler/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_eventbridge_scheduler/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_eventbridge_scheduler/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_eventbridge_scheduler/models/throttling_exception.py` |
| `InternalServerException` | `amazon_eventbridge_scheduler/models/internal_server_exception.py` |

