# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonEventbridgeSchedulerClient](amazon_eventbridge_scheduler/client.py)

## ScheduleGroups

> Source: [ScheduleGroups](amazon_eventbridge_scheduler/apis/schedule_groups.py)

<details>
<summary><code>def create_schedule_group(name: str, *, body: ScheduleGroupsRequest | ScheduleGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateScheduleGroupOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates the specified schedule group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.schedule_groups.create_schedule_group("some example string")
    # TODO: Handle 'response' of type CreateScheduleGroupOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateScheduleGroupErrorBody
```

**Async**

```python
try:
    response = await async_client.schedule_groups.create_schedule_group("some example string")
    # TODO: Handle 'response' of type CreateScheduleGroupOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateScheduleGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the schedule group that you are creating. |
| <code>body</code> | <code>[ScheduleGroupsRequest](amazon_eventbridge_scheduler/models/schedule_groups_request.py) \| [ScheduleGroupsRequestDict](amazon_eventbridge_scheduler/models/schedule_groups_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge_scheduler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateScheduleGroupOutput](amazon_eventbridge_scheduler/models/create_schedule_group_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_eventbridge_scheduler/core/exceptions.py)&#91;[CreateScheduleGroupErrorBody](amazon_eventbridge_scheduler/errors/create_schedule_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_eventbridge_scheduler/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_eventbridge_scheduler/models/service_quota_exceeded_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_eventbridge_scheduler/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_eventbridge_scheduler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_eventbridge_scheduler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge_scheduler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_schedule_group(name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified schedule group. Deleting a schedule group results in EventBridge Scheduler deleting all schedules associated with the group. When you delete a group, it remains in a DELETING state until all of its associated schedules are deleted. Schedules associated with the group that are set to run while the schedule group is in the process of being deleted might continue to invoke their targets until the schedule group and its associated schedules are deleted. This operation is eventually consistent.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.schedule_groups.delete_schedule_group("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteScheduleGroupErrorBody
```

**Async**

```python
try:
    response = await async_client.schedule_groups.delete_schedule_group("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteScheduleGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the schedule group to delete. |
| <code>client_token</code> | <code>str \| None</code> | Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If you do not specify a client token, EventBridge Scheduler uses a randomly generated token for the request to ensure idempotency.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge_scheduler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_eventbridge_scheduler/core/exceptions.py)&#91;[DeleteScheduleGroupErrorBody](amazon_eventbridge_scheduler/errors/delete_schedule_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_eventbridge_scheduler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_eventbridge_scheduler/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_eventbridge_scheduler/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_eventbridge_scheduler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_eventbridge_scheduler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge_scheduler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_schedule_group(name: str, *, request_options: RequestOptionsOrDict | None = None) -> GetScheduleGroupOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the specified schedule group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.schedule_groups.get_schedule_group("some example string")
    # TODO: Handle 'response' of type GetScheduleGroupOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetScheduleGroupErrorBody
```

**Async**

```python
try:
    response = await async_client.schedule_groups.get_schedule_group("some example string")
    # TODO: Handle 'response' of type GetScheduleGroupOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetScheduleGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the schedule group to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge_scheduler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetScheduleGroupOutput](amazon_eventbridge_scheduler/models/get_schedule_group_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_eventbridge_scheduler/core/exceptions.py)&#91;[GetScheduleGroupErrorBody](amazon_eventbridge_scheduler/errors/get_schedule_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_eventbridge_scheduler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_eventbridge_scheduler/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_eventbridge_scheduler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_eventbridge_scheduler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge_scheduler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_schedule_groups(*, name_prefix: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListScheduleGroupsOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of your schedule groups.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.schedule_groups.list_schedule_groups()
    # TODO: Handle 'response' of type ListScheduleGroupsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListScheduleGroupsErrorBody
```

**Async**

```python
try:
    response = await async_client.schedule_groups.list_schedule_groups()
    # TODO: Handle 'response' of type ListScheduleGroupsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListScheduleGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name_prefix</code> | <code>str \| None</code> | The name prefix that you can use to return a filtered list of your schedule groups.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token returned by a previous call to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | If specified, limits the number of results returned by this operation. The operation also returns a NextToken which you can use in a subsequent operation to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge_scheduler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListScheduleGroupsOutput](amazon_eventbridge_scheduler/models/list_schedule_groups_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_eventbridge_scheduler/core/exceptions.py)&#91;[ListScheduleGroupsErrorBody](amazon_eventbridge_scheduler/errors/list_schedule_groups_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_eventbridge_scheduler/models/validation_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_eventbridge_scheduler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_eventbridge_scheduler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge_scheduler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Schedules

> Source: [Schedules](amazon_eventbridge_scheduler/apis/schedules.py)

<details>
<summary><code>def create_schedule(name: str, *, body: SchedulesRequest | SchedulesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateScheduleOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates the specified schedule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.schedules.create_schedule("some example string")
    # TODO: Handle 'response' of type CreateScheduleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateScheduleErrorBody
```

**Async**

```python
try:
    response = await async_client.schedules.create_schedule("some example string")
    # TODO: Handle 'response' of type CreateScheduleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateScheduleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the schedule that you are creating. |
| <code>body</code> | <code>[SchedulesRequest](amazon_eventbridge_scheduler/models/schedules_request.py) \| [SchedulesRequestDict](amazon_eventbridge_scheduler/models/schedules_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge_scheduler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateScheduleOutput](amazon_eventbridge_scheduler/models/create_schedule_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_eventbridge_scheduler/core/exceptions.py)&#91;[CreateScheduleErrorBody](amazon_eventbridge_scheduler/errors/create_schedule_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_eventbridge_scheduler/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_eventbridge_scheduler/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_eventbridge_scheduler/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_eventbridge_scheduler/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_eventbridge_scheduler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_eventbridge_scheduler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge_scheduler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_schedule(name: str, *, group_name: str | None = None, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified schedule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.schedules.delete_schedule("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteScheduleErrorBody
```

**Async**

```python
try:
    response = await async_client.schedules.delete_schedule("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteScheduleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the schedule to delete. |
| <code>group_name</code> | <code>str \| None</code> | The name of the schedule group associated with this schedule. If you omit this, the default schedule group is used.<br>**Default**: <code>None</code> |
| <code>client_token</code> | <code>str \| None</code> | Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If you do not specify a client token, EventBridge Scheduler uses a randomly generated token for the request to ensure idempotency.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge_scheduler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_eventbridge_scheduler/core/exceptions.py)&#91;[DeleteScheduleErrorBody](amazon_eventbridge_scheduler/errors/delete_schedule_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_eventbridge_scheduler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_eventbridge_scheduler/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_eventbridge_scheduler/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_eventbridge_scheduler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_eventbridge_scheduler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge_scheduler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_schedule(name: str, *, group_name: str | None = None, request_options: RequestOptionsOrDict | None = None) -> GetScheduleOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the specified schedule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.schedules.get_schedule("some example string")
    # TODO: Handle 'response' of type GetScheduleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetScheduleErrorBody
```

**Async**

```python
try:
    response = await async_client.schedules.get_schedule("some example string")
    # TODO: Handle 'response' of type GetScheduleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetScheduleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the schedule to retrieve. |
| <code>group_name</code> | <code>str \| None</code> | The name of the schedule group associated with this schedule. If you omit this, EventBridge Scheduler assumes that the schedule is associated with the default group.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge_scheduler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetScheduleOutput](amazon_eventbridge_scheduler/models/get_schedule_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_eventbridge_scheduler/core/exceptions.py)&#91;[GetScheduleErrorBody](amazon_eventbridge_scheduler/errors/get_schedule_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_eventbridge_scheduler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_eventbridge_scheduler/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_eventbridge_scheduler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_eventbridge_scheduler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge_scheduler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_schedules(*, schedule_group: str | None = None, name_prefix: str | None = None, state: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListSchedulesOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a paginated list of your EventBridge Scheduler schedules.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.schedules.list_schedules()
    # TODO: Handle 'response' of type ListSchedulesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSchedulesErrorBody
```

**Async**

```python
try:
    response = await async_client.schedules.list_schedules()
    # TODO: Handle 'response' of type ListSchedulesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSchedulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>schedule_group</code> | <code>str \| None</code> | If specified, only lists the schedules whose associated schedule group matches the given filter.<br>**Default**: <code>None</code> |
| <code>name_prefix</code> | <code>str \| None</code> | Schedule name prefix to return the filtered list of resources.<br>**Default**: <code>None</code> |
| <code>state</code> | <code>str \| None</code> | If specified, only lists the schedules whose current state matches the given filter.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token returned by a previous call to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | If specified, limits the number of results returned by this operation. The operation also returns a NextToken which you can use in a subsequent operation to retrieve the next set of results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge_scheduler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListSchedulesOutput](amazon_eventbridge_scheduler/models/list_schedules_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_eventbridge_scheduler/core/exceptions.py)&#91;[ListSchedulesErrorBody](amazon_eventbridge_scheduler/errors/list_schedules_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_eventbridge_scheduler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_eventbridge_scheduler/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_eventbridge_scheduler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_eventbridge_scheduler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge_scheduler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_schedule(name: str, *, body: SchedulesRequestUpdateSchedule | SchedulesRequestUpdateScheduleDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateScheduleOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified schedule. When you call UpdateSchedule, EventBridge Scheduler uses all values, including empty values, specified in the request and overrides the existing schedule. This is by design. This means that if you do not set an optional field in your request, that field will be set to its system-default value after the update. Before calling this operation, we recommend that you call the GetSchedule API operation and make a note of all optional parameters for your UpdateSchedule call.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.schedules.update_schedule("some example string")
    # TODO: Handle 'response' of type UpdateScheduleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateScheduleErrorBody
```

**Async**

```python
try:
    response = await async_client.schedules.update_schedule("some example string")
    # TODO: Handle 'response' of type UpdateScheduleOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateScheduleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the schedule that you are updating. |
| <code>body</code> | <code>[SchedulesRequestUpdateSchedule](amazon_eventbridge_scheduler/models/schedules_request_update_schedule.py) \| [SchedulesRequestUpdateScheduleDict](amazon_eventbridge_scheduler/models/schedules_request_update_schedule.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge_scheduler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateScheduleOutput](amazon_eventbridge_scheduler/models/update_schedule_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_eventbridge_scheduler/core/exceptions.py)&#91;[UpdateScheduleErrorBody](amazon_eventbridge_scheduler/errors/update_schedule_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_eventbridge_scheduler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_eventbridge_scheduler/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_eventbridge_scheduler/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_eventbridge_scheduler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_eventbridge_scheduler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge_scheduler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_eventbridge_scheduler/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags associated with the Scheduler resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the EventBridge Scheduler resource for which you want to view tags. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge_scheduler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListTagsForResourceOutput](amazon_eventbridge_scheduler/models/list_tags_for_resource_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_eventbridge_scheduler/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_eventbridge_scheduler/errors/list_tags_for_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_eventbridge_scheduler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_eventbridge_scheduler/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_eventbridge_scheduler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_eventbridge_scheduler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge_scheduler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns one or more tags (key-value pairs) to the specified EventBridge Scheduler resource. You can only assign tags to schedule groups.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the schedule group that you are adding tags to. |
| <code>body</code> | <code>[TagsRequest](amazon_eventbridge_scheduler/models/tags_request.py) \| [TagsRequestDict](amazon_eventbridge_scheduler/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge_scheduler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_eventbridge_scheduler/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_eventbridge_scheduler/errors/tag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_eventbridge_scheduler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_eventbridge_scheduler/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_eventbridge_scheduler/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_eventbridge_scheduler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_eventbridge_scheduler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge_scheduler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more tags from the specified EventBridge Scheduler schedule group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the schedule group from which you are removing tags. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The list of tag keys to remove from the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge_scheduler/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_eventbridge_scheduler/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_eventbridge_scheduler/errors/untag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_eventbridge_scheduler/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_eventbridge_scheduler/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_eventbridge_scheduler/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_eventbridge_scheduler/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_eventbridge_scheduler/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge_scheduler/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

