from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_schedule_error import CreateScheduleErrorBody, create_schedule_error_mapper
from ..errors.delete_schedule_error import DeleteScheduleErrorBody, delete_schedule_error_mapper
from ..errors.get_schedule_error import GetScheduleErrorBody, get_schedule_error_mapper
from ..errors.list_schedules_error import ListSchedulesErrorBody, list_schedules_error_mapper
from ..errors.update_schedule_error import UpdateScheduleErrorBody, update_schedule_error_mapper
from ..models.create_schedule_output import CreateScheduleOutput
from ..models.get_schedule_output import GetScheduleOutput
from ..models.list_schedules_output import ListSchedulesOutput
from ..models.schedules_request import SchedulesRequest, SchedulesRequestDict
from ..models.schedules_request_update_schedule import (
    SchedulesRequestUpdateSchedule,
    SchedulesRequestUpdateScheduleDict,
)
from ..models.update_schedule_output import UpdateScheduleOutput
from ..server.server import Server


class Schedules:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SchedulesWithRawResponse(client, server, auth)

    def create_schedule(
        self,
        name: str,
        *,
        body: SchedulesRequest | SchedulesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateScheduleOutput:
        """Creates the specified schedule.

        Args:
            name: The name of the schedule that you are creating.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_schedule(name, body=body, request_options=request_options))

    def delete_schedule(
        self,
        name: str,
        *,
        group_name: str | None = None,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the specified schedule.

        Args:
            name: The name of the schedule to delete.
            group_name: The name of the schedule group associated with this schedule. If you omit this, the default
                schedule group is used.
            client_token: Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If you
                do not specify a client token, EventBridge Scheduler uses a randomly generated token for the request to
                ensure idempotency.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_schedule(
                name, group_name=group_name, client_token=client_token, request_options=request_options
            ),
        )

    def get_schedule(
        self, name: str, *, group_name: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> GetScheduleOutput:
        """Retrieves the specified schedule.

        Args:
            name: The name of the schedule to retrieve.
            group_name: The name of the schedule group associated with this schedule. If you omit this, EventBridge
                Scheduler assumes that the schedule is associated with the default group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_schedule(name, group_name=group_name, request_options=request_options)
        )

    def list_schedules(
        self,
        *,
        schedule_group: str | None = None,
        name_prefix: str | None = None,
        state: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSchedulesOutput:
        """Returns a paginated list of your EventBridge Scheduler schedules.

        Args:
            schedule_group: If specified, only lists the schedules whose associated schedule group matches the given
                filter.
            name_prefix: Schedule name prefix to return the filtered list of resources.
            state: If specified, only lists the schedules whose current state matches the given filter.
            next_token: The token returned by a previous call to retrieve the next set of results.
            max_results: If specified, limits the number of results returned by this operation. The operation also
                returns a NextToken which you can use in a subsequent operation to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_schedules(
                schedule_group=schedule_group,
                name_prefix=name_prefix,
                state=state,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_schedule(
        self,
        name: str,
        *,
        body: SchedulesRequestUpdateSchedule | SchedulesRequestUpdateScheduleDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateScheduleOutput:
        """Updates the specified schedule. When you call UpdateSchedule, EventBridge Scheduler uses all values,
        including empty values, specified in the request and overrides the existing schedule. This is by design. This
        means that if you do not set an optional field in your request, that field will be set to its system-default
        value after the update. Before calling this operation, we recommend that you call the GetSchedule API operation
        and make a note of all optional parameters for your UpdateSchedule call.

        Args:
            name: The name of the schedule that you are updating.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.update_schedule(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> SchedulesWithRawResponse:
        return self._with_raw_response


class AsyncSchedules:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSchedulesWithRawResponse(client, server, auth)

    async def create_schedule(
        self,
        name: str,
        *,
        body: SchedulesRequest | SchedulesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateScheduleOutput:
        """Creates the specified schedule.

        Args:
            name: The name of the schedule that you are creating.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_schedule(name, body=body, request_options=request_options))

    async def delete_schedule(
        self,
        name: str,
        *,
        group_name: str | None = None,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the specified schedule.

        Args:
            name: The name of the schedule to delete.
            group_name: The name of the schedule group associated with this schedule. If you omit this, the default
                schedule group is used.
            client_token: Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If you
                do not specify a client token, EventBridge Scheduler uses a randomly generated token for the request to
                ensure idempotency.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_schedule(
                name, group_name=group_name, client_token=client_token, request_options=request_options
            ),
        )

    async def get_schedule(
        self, name: str, *, group_name: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetScheduleOutput:
        """Retrieves the specified schedule.

        Args:
            name: The name of the schedule to retrieve.
            group_name: The name of the schedule group associated with this schedule. If you omit this, EventBridge
                Scheduler assumes that the schedule is associated with the default group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_schedule(name, group_name=group_name, request_options=request_options)
        )

    async def list_schedules(
        self,
        *,
        schedule_group: str | None = None,
        name_prefix: str | None = None,
        state: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSchedulesOutput:
        """Returns a paginated list of your EventBridge Scheduler schedules.

        Args:
            schedule_group: If specified, only lists the schedules whose associated schedule group matches the given
                filter.
            name_prefix: Schedule name prefix to return the filtered list of resources.
            state: If specified, only lists the schedules whose current state matches the given filter.
            next_token: The token returned by a previous call to retrieve the next set of results.
            max_results: If specified, limits the number of results returned by this operation. The operation also
                returns a NextToken which you can use in a subsequent operation to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_schedules(
                schedule_group=schedule_group,
                name_prefix=name_prefix,
                state=state,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_schedule(
        self,
        name: str,
        *,
        body: SchedulesRequestUpdateSchedule | SchedulesRequestUpdateScheduleDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateScheduleOutput:
        """Updates the specified schedule. When you call UpdateSchedule, EventBridge Scheduler uses all values,
        including empty values, specified in the request and overrides the existing schedule. This is by design. This
        means that if you do not set an optional field in your request, that field will be set to its system-default
        value after the update. Before calling this operation, we recommend that you call the GetSchedule API operation
        and make a note of all optional parameters for your UpdateSchedule call.

        Args:
            name: The name of the schedule that you are updating.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ResourceNotFoundException | ConflictException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.update_schedule(name, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSchedulesWithRawResponse:
        return self._with_raw_response


class SchedulesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_schedule(
        self,
        name: str,
        *,
        body: SchedulesRequest | SchedulesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateScheduleOutput, CreateScheduleErrorBody]:
        """Creates the specified schedule.

        Args:
            name: The name of the schedule that you are creating.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/schedules/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SchedulesRequest | SchedulesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateScheduleOutput],
            error_mapper=create_schedule_error_mapper,
            request_options=request_options,
        )

    def delete_schedule(
        self,
        name: str,
        *,
        group_name: str | None = None,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteScheduleErrorBody]:
        """Deletes the specified schedule.

        Args:
            name: The name of the schedule to delete.
            group_name: The name of the schedule group associated with this schedule. If you omit this, the default
                schedule group is used.
            client_token: Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If you
                do not specify a client token, EventBridge Scheduler uses a randomly generated token for the request to
                ensure idempotency.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/schedules/{Name}"),
            path_params=[param[str]("Name", name)],
            query_params=[param[str | None]("groupName", group_name), param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_schedule_error_mapper,
            request_options=request_options,
        )

    def get_schedule(
        self, name: str, *, group_name: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetScheduleOutput, GetScheduleErrorBody]:
        """Retrieves the specified schedule.

        Args:
            name: The name of the schedule to retrieve.
            group_name: The name of the schedule group associated with this schedule. If you omit this, EventBridge
                Scheduler assumes that the schedule is associated with the default group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/schedules/{Name}"),
            path_params=[param[str]("Name", name)],
            query_params=[param[str | None]("groupName", group_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetScheduleOutput],
            error_mapper=get_schedule_error_mapper,
            request_options=request_options,
        )

    def list_schedules(
        self,
        *,
        schedule_group: str | None = None,
        name_prefix: str | None = None,
        state: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSchedulesOutput, ListSchedulesErrorBody]:
        """Returns a paginated list of your EventBridge Scheduler schedules.

        Args:
            schedule_group: If specified, only lists the schedules whose associated schedule group matches the given
                filter.
            name_prefix: Schedule name prefix to return the filtered list of resources.
            state: If specified, only lists the schedules whose current state matches the given filter.
            next_token: The token returned by a previous call to retrieve the next set of results.
            max_results: If specified, limits the number of results returned by this operation. The operation also
                returns a NextToken which you can use in a subsequent operation to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/schedules"),
            query_params=[
                param[str | None]("ScheduleGroup", schedule_group),
                param[str | None]("NamePrefix", name_prefix),
                param[str | None]("State", state),
                param[str | None]("NextToken", next_token),
                param[int | None]("MaxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSchedulesOutput],
            error_mapper=list_schedules_error_mapper,
            request_options=request_options,
        )

    def update_schedule(
        self,
        name: str,
        *,
        body: SchedulesRequestUpdateSchedule | SchedulesRequestUpdateScheduleDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateScheduleOutput, UpdateScheduleErrorBody]:
        """Updates the specified schedule. When you call UpdateSchedule, EventBridge Scheduler uses all values,
        including empty values, specified in the request and overrides the existing schedule. This is by design. This
        means that if you do not set an optional field in your request, that field will be set to its system-default
        value after the update. Before calling this operation, we recommend that you call the GetSchedule API operation
        and make a note of all optional parameters for your UpdateSchedule call.

        Args:
            name: The name of the schedule that you are updating.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/schedules/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SchedulesRequestUpdateSchedule | SchedulesRequestUpdateScheduleDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateScheduleOutput],
            error_mapper=update_schedule_error_mapper,
            request_options=request_options,
        )


class AsyncSchedulesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_schedule(
        self,
        name: str,
        *,
        body: SchedulesRequest | SchedulesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateScheduleOutput, CreateScheduleErrorBody]:
        """Creates the specified schedule.

        Args:
            name: The name of the schedule that you are creating.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/schedules/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SchedulesRequest | SchedulesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateScheduleOutput],
            error_mapper=create_schedule_error_mapper,
            request_options=request_options,
        )

    async def delete_schedule(
        self,
        name: str,
        *,
        group_name: str | None = None,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteScheduleErrorBody]:
        """Deletes the specified schedule.

        Args:
            name: The name of the schedule to delete.
            group_name: The name of the schedule group associated with this schedule. If you omit this, the default
                schedule group is used.
            client_token: Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If you
                do not specify a client token, EventBridge Scheduler uses a randomly generated token for the request to
                ensure idempotency.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/schedules/{Name}"),
            path_params=[param[str]("Name", name)],
            query_params=[param[str | None]("groupName", group_name), param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_schedule_error_mapper,
            request_options=request_options,
        )

    async def get_schedule(
        self, name: str, *, group_name: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetScheduleOutput, GetScheduleErrorBody]:
        """Retrieves the specified schedule.

        Args:
            name: The name of the schedule to retrieve.
            group_name: The name of the schedule group associated with this schedule. If you omit this, EventBridge
                Scheduler assumes that the schedule is associated with the default group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/schedules/{Name}"),
            path_params=[param[str]("Name", name)],
            query_params=[param[str | None]("groupName", group_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetScheduleOutput],
            error_mapper=get_schedule_error_mapper,
            request_options=request_options,
        )

    async def list_schedules(
        self,
        *,
        schedule_group: str | None = None,
        name_prefix: str | None = None,
        state: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSchedulesOutput, ListSchedulesErrorBody]:
        """Returns a paginated list of your EventBridge Scheduler schedules.

        Args:
            schedule_group: If specified, only lists the schedules whose associated schedule group matches the given
                filter.
            name_prefix: Schedule name prefix to return the filtered list of resources.
            state: If specified, only lists the schedules whose current state matches the given filter.
            next_token: The token returned by a previous call to retrieve the next set of results.
            max_results: If specified, limits the number of results returned by this operation. The operation also
                returns a NextToken which you can use in a subsequent operation to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/schedules"),
            query_params=[
                param[str | None]("ScheduleGroup", schedule_group),
                param[str | None]("NamePrefix", name_prefix),
                param[str | None]("State", state),
                param[str | None]("NextToken", next_token),
                param[int | None]("MaxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSchedulesOutput],
            error_mapper=list_schedules_error_mapper,
            request_options=request_options,
        )

    async def update_schedule(
        self,
        name: str,
        *,
        body: SchedulesRequestUpdateSchedule | SchedulesRequestUpdateScheduleDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateScheduleOutput, UpdateScheduleErrorBody]:
        """Updates the specified schedule. When you call UpdateSchedule, EventBridge Scheduler uses all values,
        including empty values, specified in the request and overrides the existing schedule. This is by design. This
        means that if you do not set an optional field in your request, that field will be set to its system-default
        value after the update. Before calling this operation, we recommend that you call the GetSchedule API operation
        and make a note of all optional parameters for your UpdateSchedule call.

        Args:
            name: The name of the schedule that you are updating.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/schedules/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SchedulesRequestUpdateSchedule | SchedulesRequestUpdateScheduleDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateScheduleOutput],
            error_mapper=update_schedule_error_mapper,
            request_options=request_options,
        )
