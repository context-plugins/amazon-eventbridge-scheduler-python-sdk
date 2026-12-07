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
from ..errors.create_schedule_group_error import CreateScheduleGroupErrorBody, create_schedule_group_error_mapper
from ..errors.delete_schedule_group_error import DeleteScheduleGroupErrorBody, delete_schedule_group_error_mapper
from ..errors.get_schedule_group_error import GetScheduleGroupErrorBody, get_schedule_group_error_mapper
from ..errors.list_schedule_groups_error import ListScheduleGroupsErrorBody, list_schedule_groups_error_mapper
from ..models.create_schedule_group_output import CreateScheduleGroupOutput
from ..models.get_schedule_group_output import GetScheduleGroupOutput
from ..models.list_schedule_groups_output import ListScheduleGroupsOutput
from ..models.schedule_groups_request import ScheduleGroupsRequest, ScheduleGroupsRequestDict
from ..server.server import Server


class ScheduleGroups:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ScheduleGroupsWithRawResponse(client, server, auth)

    def create_schedule_group(
        self,
        name: str,
        *,
        body: ScheduleGroupsRequest | ScheduleGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateScheduleGroupOutput:
        """Creates the specified schedule group.

        Args:
            name: The name of the schedule group that you are creating.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                ConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_schedule_group(name, body=body, request_options=request_options))

    def delete_schedule_group(
        self, name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the specified schedule group. Deleting a schedule group results in EventBridge Scheduler deleting all
        schedules associated with the group. When you delete a group, it remains in a DELETING state until all of its
        associated schedules are deleted. Schedules associated with the group that are set to run while the schedule
        group is in the process of being deleted might continue to invoke their targets until the schedule group and its
        associated schedules are deleted. This operation is eventually consistent.

        Args:
            name: The name of the schedule group to delete.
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
            self._with_raw_response.delete_schedule_group(
                name, client_token=client_token, request_options=request_options
            ),
        )

    def get_schedule_group(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetScheduleGroupOutput:
        """Retrieves the specified schedule group.

        Args:
            name: The name of the schedule group to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_schedule_group(name, request_options=request_options))

    def list_schedule_groups(
        self,
        *,
        name_prefix: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListScheduleGroupsOutput:
        """Returns a paginated list of your schedule groups.

        Args:
            name_prefix: The name prefix that you can use to return a filtered list of your schedule groups.
            next_token: The token returned by a previous call to retrieve the next set of results.
            max_results: If specified, limits the number of results returned by this operation. The operation also
                returns a NextToken which you can use in a subsequent operation to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_schedule_groups(
                name_prefix=name_prefix, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ScheduleGroupsWithRawResponse:
        return self._with_raw_response


class AsyncScheduleGroups:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncScheduleGroupsWithRawResponse(client, server, auth)

    async def create_schedule_group(
        self,
        name: str,
        *,
        body: ScheduleGroupsRequest | ScheduleGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateScheduleGroupOutput:
        """Creates the specified schedule group.

        Args:
            name: The name of the schedule group that you are creating.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ServiceQuotaExceededException ThrottlingException
                ValidationException ``error`` is ``ValidationException | ServiceQuotaExceededException |
                ConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_schedule_group(name, body=body, request_options=request_options)
        )

    async def delete_schedule_group(
        self, name: str, *, client_token: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes the specified schedule group. Deleting a schedule group results in EventBridge Scheduler deleting all
        schedules associated with the group. When you delete a group, it remains in a DELETING state until all of its
        associated schedules are deleted. Schedules associated with the group that are set to run while the schedule
        group is in the process of being deleted might continue to invoke their targets until the schedule group and its
        associated schedules are deleted. This operation is eventually consistent.

        Args:
            name: The name of the schedule group to delete.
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
            await self._with_raw_response.delete_schedule_group(
                name, client_token=client_token, request_options=request_options
            ),
        )

    async def get_schedule_group(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetScheduleGroupOutput:
        """Retrieves the specified schedule group.

        Args:
            name: The name of the schedule group to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_schedule_group(name, request_options=request_options))

    async def list_schedule_groups(
        self,
        *,
        name_prefix: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListScheduleGroupsOutput:
        """Returns a paginated list of your schedule groups.

        Args:
            name_prefix: The name prefix that you can use to return a filtered list of your schedule groups.
            next_token: The token returned by a previous call to retrieve the next set of results.
            max_results: If specified, limits the number of results returned by this operation. The operation also
                returns a NextToken which you can use in a subsequent operation to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_schedule_groups(
                name_prefix=name_prefix, next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncScheduleGroupsWithRawResponse:
        return self._with_raw_response


class ScheduleGroupsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_schedule_group(
        self,
        name: str,
        *,
        body: ScheduleGroupsRequest | ScheduleGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateScheduleGroupOutput, CreateScheduleGroupErrorBody]:
        """Creates the specified schedule group.

        Args:
            name: The name of the schedule group that you are creating.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/schedule-groups/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ScheduleGroupsRequest | ScheduleGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateScheduleGroupOutput],
            error_mapper=create_schedule_group_error_mapper,
            request_options=request_options,
        )

    def delete_schedule_group(
        self, name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteScheduleGroupErrorBody]:
        """Deletes the specified schedule group. Deleting a schedule group results in EventBridge Scheduler deleting all
        schedules associated with the group. When you delete a group, it remains in a DELETING state until all of its
        associated schedules are deleted. Schedules associated with the group that are set to run while the schedule
        group is in the process of being deleted might continue to invoke their targets until the schedule group and its
        associated schedules are deleted. This operation is eventually consistent.

        Args:
            name: The name of the schedule group to delete.
            client_token: Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If you
                do not specify a client token, EventBridge Scheduler uses a randomly generated token for the request to
                ensure idempotency.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/schedule-groups/{Name}"),
            path_params=[param[str]("Name", name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_schedule_group_error_mapper,
            request_options=request_options,
        )

    def get_schedule_group(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetScheduleGroupOutput, GetScheduleGroupErrorBody]:
        """Retrieves the specified schedule group.

        Args:
            name: The name of the schedule group to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/schedule-groups/{Name}"),
            path_params=[param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetScheduleGroupOutput],
            error_mapper=get_schedule_group_error_mapper,
            request_options=request_options,
        )

    def list_schedule_groups(
        self,
        *,
        name_prefix: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListScheduleGroupsOutput, ListScheduleGroupsErrorBody]:
        """Returns a paginated list of your schedule groups.

        Args:
            name_prefix: The name prefix that you can use to return a filtered list of your schedule groups.
            next_token: The token returned by a previous call to retrieve the next set of results.
            max_results: If specified, limits the number of results returned by this operation. The operation also
                returns a NextToken which you can use in a subsequent operation to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/schedule-groups"),
            query_params=[
                param[str | None]("NamePrefix", name_prefix),
                param[str | None]("NextToken", next_token),
                param[int | None]("MaxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListScheduleGroupsOutput],
            error_mapper=list_schedule_groups_error_mapper,
            request_options=request_options,
        )


class AsyncScheduleGroupsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_schedule_group(
        self,
        name: str,
        *,
        body: ScheduleGroupsRequest | ScheduleGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateScheduleGroupOutput, CreateScheduleGroupErrorBody]:
        """Creates the specified schedule group.

        Args:
            name: The name of the schedule group that you are creating.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/schedule-groups/{Name}"),
            path_params=[param[str]("Name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ScheduleGroupsRequest | ScheduleGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateScheduleGroupOutput],
            error_mapper=create_schedule_group_error_mapper,
            request_options=request_options,
        )

    async def delete_schedule_group(
        self, name: str, *, client_token: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteScheduleGroupErrorBody]:
        """Deletes the specified schedule group. Deleting a schedule group results in EventBridge Scheduler deleting all
        schedules associated with the group. When you delete a group, it remains in a DELETING state until all of its
        associated schedules are deleted. Schedules associated with the group that are set to run while the schedule
        group is in the process of being deleted might continue to invoke their targets until the schedule group and its
        associated schedules are deleted. This operation is eventually consistent.

        Args:
            name: The name of the schedule group to delete.
            client_token: Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If you
                do not specify a client token, EventBridge Scheduler uses a randomly generated token for the request to
                ensure idempotency.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/schedule-groups/{Name}"),
            path_params=[param[str]("Name", name)],
            query_params=[param[str | None]("clientToken", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_schedule_group_error_mapper,
            request_options=request_options,
        )

    async def get_schedule_group(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetScheduleGroupOutput, GetScheduleGroupErrorBody]:
        """Retrieves the specified schedule group.

        Args:
            name: The name of the schedule group to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/schedule-groups/{Name}"),
            path_params=[param[str]("Name", name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetScheduleGroupOutput],
            error_mapper=get_schedule_group_error_mapper,
            request_options=request_options,
        )

    async def list_schedule_groups(
        self,
        *,
        name_prefix: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListScheduleGroupsOutput, ListScheduleGroupsErrorBody]:
        """Returns a paginated list of your schedule groups.

        Args:
            name_prefix: The name prefix that you can use to return a filtered list of your schedule groups.
            next_token: The token returned by a previous call to retrieve the next set of results.
            max_results: If specified, limits the number of results returned by this operation. The operation also
                returns a NextToken which you can use in a subsequent operation to retrieve the next set of results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/schedule-groups"),
            query_params=[
                param[str | None]("NamePrefix", name_prefix),
                param[str | None]("NextToken", next_token),
                param[int | None]("MaxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListScheduleGroupsOutput],
            error_mapper=list_schedule_groups_error_mapper,
            request_options=request_options,
        )
