from typing import Optional, Any, List, Dict, Literal, Union
import abc
from ..client import SeamHttpClient, AsyncSeamHttpClient
from ..route import route_metadata
from ..null import Null
from ..resources import PoolSchedule
from ..response import unwrap
from ..response import unwrap_list
from ..pagination import PaginatedList


class AbstractPoolsSchedules(abc.ABC):

    @abc.abstractmethod
    def create(
        self,
        *,
        device_id: str,
        ends_at: str,
        starts_at: str,
        temperature_setting: Dict[str, Any],
        name: Optional[str] = None,
        pool_schedule_key: Optional[str] = None,
    ) -> PoolSchedule:
        """Creates a pool schedule, which heats specified pool or spa water to a set point from ``starts_at`` until ``ends_at``. When the schedule ends, Seam turns the heating off unless another schedule is active. When schedules on the same water overlap, Seam heats to the highest set point among them. The set point must be within the range reported by the device's ``properties.min_heating_set_point_*`` and ``properties.max_heating_set_point_*`` fields.

        :param device_id: ID of the device for the pool or spa water that the schedule heats.

        :param ends_at: Date and time at which Seam stops heating for this schedule, in `ISO 8601 <https://www.iso.org/iso-8601-date-and-time-format.html>`_ format.

        :param starts_at: Date and time at which Seam starts heating the water, in `ISO 8601 <https://www.iso.org/iso-8601-date-and-time-format.html>`_ format. Heating can take hours, so set this early enough for the water to reach the set point.

        :param temperature_setting: Temperature setting that Seam applies during the schedule.

        :param name: Name of the pool schedule.

        :param pool_schedule_key: Your key for the pool schedule, for example the ID of the reservation it heats the pool for. Use it to find the schedule with ``/pools/schedules/list``.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    def delete(self, *, pool_schedule_id: str) -> None:
        """Deletes a specified pool schedule. If the schedule is active, Seam turns the heating off right away unless another schedule is active. A client session for a customer can delete only the pool schedules that it created. A pool schedule that a reservation automation created follows its reservation and cannot be deleted.

        :param pool_schedule_id: ID of the pool schedule that you want to delete."""
        raise NotImplementedError()

    @abc.abstractmethod
    def get(self, *, pool_schedule_id: str) -> PoolSchedule:
        """Returns a specified pool schedule.

        :param pool_schedule_id: ID of the pool schedule that you want to get.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    def list(
        self,
        *,
        device_ids: Optional[List[str]] = None,
        limit: Optional[int] = None,
        page_cursor: Optional[Union[str, Null]] = None,
        pool_schedule_key: Optional[str] = None,
    ) -> List[PoolSchedule]:
        """Returns a list of pool schedules, newest first.

        :param device_ids: IDs of the pool or spa devices for which you want to list schedules.

        :param limit: Maximum number of records to return per page.

        :param page_cursor: Identifies the specific page of results to return, obtained from the previous page's ``next_page_cursor``.

        :param pool_schedule_key: Key of the pool schedules that you want to list.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    def update(
        self,
        *,
        pool_schedule_id: str,
        ends_at: Optional[str] = None,
        name: Optional[str] = None,
        pool_schedule_key: Optional[str] = None,
        starts_at: Optional[str] = None,
        temperature_setting: Optional[Dict[str, Any]] = None,
    ) -> None:
        """Updates a specified pool schedule. Seam applies the change to the pool or spa right away if it affects the heating now. A client session for a customer can update only the pool schedules that it created. A pool schedule that a reservation automation created follows its reservation and cannot be updated.

        :param pool_schedule_id: ID of the pool schedule that you want to update.

        :param ends_at: Date and time at which Seam stops heating for this schedule, in `ISO 8601 <https://www.iso.org/iso-8601-date-and-time-format.html>`_ format.

        :param name: Name of the pool schedule.

        :param pool_schedule_key: Your key for the pool schedule.

        :param starts_at: Date and time at which Seam starts heating the water, in `ISO 8601 <https://www.iso.org/iso-8601-date-and-time-format.html>`_ format.

        :param temperature_setting: Temperature setting that Seam applies during the schedule.
        """
        raise NotImplementedError()


class AbstractAsyncPoolsSchedules(abc.ABC):

    @abc.abstractmethod
    async def create(
        self,
        *,
        device_id: str,
        ends_at: str,
        starts_at: str,
        temperature_setting: Dict[str, Any],
        name: Optional[str] = None,
        pool_schedule_key: Optional[str] = None,
    ) -> PoolSchedule:
        """Creates a pool schedule, which heats specified pool or spa water to a set point from ``starts_at`` until ``ends_at``. When the schedule ends, Seam turns the heating off unless another schedule is active. When schedules on the same water overlap, Seam heats to the highest set point among them. The set point must be within the range reported by the device's ``properties.min_heating_set_point_*`` and ``properties.max_heating_set_point_*`` fields.

        :param device_id: ID of the device for the pool or spa water that the schedule heats.

        :param ends_at: Date and time at which Seam stops heating for this schedule, in `ISO 8601 <https://www.iso.org/iso-8601-date-and-time-format.html>`_ format.

        :param starts_at: Date and time at which Seam starts heating the water, in `ISO 8601 <https://www.iso.org/iso-8601-date-and-time-format.html>`_ format. Heating can take hours, so set this early enough for the water to reach the set point.

        :param temperature_setting: Temperature setting that Seam applies during the schedule.

        :param name: Name of the pool schedule.

        :param pool_schedule_key: Your key for the pool schedule, for example the ID of the reservation it heats the pool for. Use it to find the schedule with ``/pools/schedules/list``.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    async def delete(self, *, pool_schedule_id: str) -> None:
        """Deletes a specified pool schedule. If the schedule is active, Seam turns the heating off right away unless another schedule is active. A client session for a customer can delete only the pool schedules that it created. A pool schedule that a reservation automation created follows its reservation and cannot be deleted.

        :param pool_schedule_id: ID of the pool schedule that you want to delete."""
        raise NotImplementedError()

    @abc.abstractmethod
    async def get(self, *, pool_schedule_id: str) -> PoolSchedule:
        """Returns a specified pool schedule.

        :param pool_schedule_id: ID of the pool schedule that you want to get.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    async def list(
        self,
        *,
        device_ids: Optional[List[str]] = None,
        limit: Optional[int] = None,
        page_cursor: Optional[Union[str, Null]] = None,
        pool_schedule_key: Optional[str] = None,
    ) -> List[PoolSchedule]:
        """Returns a list of pool schedules, newest first.

        :param device_ids: IDs of the pool or spa devices for which you want to list schedules.

        :param limit: Maximum number of records to return per page.

        :param page_cursor: Identifies the specific page of results to return, obtained from the previous page's ``next_page_cursor``.

        :param pool_schedule_key: Key of the pool schedules that you want to list.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    async def update(
        self,
        *,
        pool_schedule_id: str,
        ends_at: Optional[str] = None,
        name: Optional[str] = None,
        pool_schedule_key: Optional[str] = None,
        starts_at: Optional[str] = None,
        temperature_setting: Optional[Dict[str, Any]] = None,
    ) -> None:
        """Updates a specified pool schedule. Seam applies the change to the pool or spa right away if it affects the heating now. A client session for a customer can update only the pool schedules that it created. A pool schedule that a reservation automation created follows its reservation and cannot be updated.

        :param pool_schedule_id: ID of the pool schedule that you want to update.

        :param ends_at: Date and time at which Seam stops heating for this schedule, in `ISO 8601 <https://www.iso.org/iso-8601-date-and-time-format.html>`_ format.

        :param name: Name of the pool schedule.

        :param pool_schedule_key: Your key for the pool schedule.

        :param starts_at: Date and time at which Seam starts heating the water, in `ISO 8601 <https://www.iso.org/iso-8601-date-and-time-format.html>`_ format.

        :param temperature_setting: Temperature setting that Seam applies during the schedule.
        """
        raise NotImplementedError()


class PoolsSchedules(AbstractPoolsSchedules):
    def __init__(self, client: SeamHttpClient, defaults: Dict[str, Any]):
        self.client = client
        self.defaults = defaults

    @route_metadata(
        path="/pools/schedules/create",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    def create(
        self,
        *,
        device_id: str,
        ends_at: str,
        starts_at: str,
        temperature_setting: Dict[str, Any],
        name: Optional[str] = None,
        pool_schedule_key: Optional[str] = None,
    ) -> PoolSchedule:
        """Creates a pool schedule, which heats specified pool or spa water to a set point from ``starts_at`` until ``ends_at``. When the schedule ends, Seam turns the heating off unless another schedule is active. When schedules on the same water overlap, Seam heats to the highest set point among them. The set point must be within the range reported by the device's ``properties.min_heating_set_point_*`` and ``properties.max_heating_set_point_*`` fields.

        :param device_id: ID of the device for the pool or spa water that the schedule heats.

        :param ends_at: Date and time at which Seam stops heating for this schedule, in `ISO 8601 <https://www.iso.org/iso-8601-date-and-time-format.html>`_ format.

        :param starts_at: Date and time at which Seam starts heating the water, in `ISO 8601 <https://www.iso.org/iso-8601-date-and-time-format.html>`_ format. Heating can take hours, so set this early enough for the water to reach the set point.

        :param temperature_setting: Temperature setting that Seam applies during the schedule.

        :param name: Name of the pool schedule.

        :param pool_schedule_key: Your key for the pool schedule, for example the ID of the reservation it heats the pool for. Use it to find the schedule with ``/pools/schedules/list``.

        :returns: OK"""
        json_payload: Dict[str, Any] = {}

        if device_id is not None:
            json_payload["device_id"] = device_id
        if ends_at is not None:
            json_payload["ends_at"] = ends_at
        if starts_at is not None:
            json_payload["starts_at"] = starts_at
        if temperature_setting is not None:
            json_payload["temperature_setting"] = temperature_setting
        if name is not None:
            json_payload["name"] = name
        if pool_schedule_key is not None:
            json_payload["pool_schedule_key"] = pool_schedule_key
        res = self.client.post("/pools/schedules/create", json=json_payload)

        return PoolSchedule.from_dict(
            unwrap(res, "pool_schedule", "/pools/schedules/create")
        )

    @route_metadata(
        path="/pools/schedules/delete",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    def delete(self, *, pool_schedule_id: str) -> None:
        """Deletes a specified pool schedule. If the schedule is active, Seam turns the heating off right away unless another schedule is active. A client session for a customer can delete only the pool schedules that it created. A pool schedule that a reservation automation created follows its reservation and cannot be deleted.

        :param pool_schedule_id: ID of the pool schedule that you want to delete."""
        params: Dict[str, Any] = {}

        if pool_schedule_id is not None:
            params["pool_schedule_id"] = pool_schedule_id
        self.client.delete("/pools/schedules/delete", params=params)

        return None

    @route_metadata(
        path="/pools/schedules/get",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    def get(self, *, pool_schedule_id: str) -> PoolSchedule:
        """Returns a specified pool schedule.

        :param pool_schedule_id: ID of the pool schedule that you want to get.

        :returns: OK"""
        params: Dict[str, Any] = {}

        if pool_schedule_id is not None:
            params["pool_schedule_id"] = pool_schedule_id
        res = self.client.get("/pools/schedules/get", params=params)

        return PoolSchedule.from_dict(
            unwrap(res, "pool_schedule", "/pools/schedules/get")
        )

    @route_metadata(
        path="/pools/schedules/list",
        at_least_one_parameter_names=(),
        has_pagination=True,
    )
    def list(
        self,
        *,
        device_ids: Optional[List[str]] = None,
        limit: Optional[int] = None,
        page_cursor: Optional[Union[str, Null]] = None,
        pool_schedule_key: Optional[str] = None,
    ) -> List[PoolSchedule]:
        """Returns a list of pool schedules, newest first.

        :param device_ids: IDs of the pool or spa devices for which you want to list schedules.

        :param limit: Maximum number of records to return per page.

        :param page_cursor: Identifies the specific page of results to return, obtained from the previous page's ``next_page_cursor``.

        :param pool_schedule_key: Key of the pool schedules that you want to list.

        :returns: OK"""
        params: Dict[str, Any] = {}

        if device_ids is not None:
            params["device_ids"] = device_ids
        if limit is not None:
            params["limit"] = limit
        if page_cursor is not None:
            params["page_cursor"] = page_cursor
        if pool_schedule_key is not None:
            params["pool_schedule_key"] = pool_schedule_key
        res = self.client.get("/pools/schedules/list", params=params)

        return PaginatedList(
            [
                PoolSchedule.from_dict(item)
                for item in unwrap_list(res, "pool_schedules", "/pools/schedules/list")
            ],
            pagination=res.get("pagination"),
        )

    @route_metadata(
        path="/pools/schedules/update",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    def update(
        self,
        *,
        pool_schedule_id: str,
        ends_at: Optional[str] = None,
        name: Optional[str] = None,
        pool_schedule_key: Optional[str] = None,
        starts_at: Optional[str] = None,
        temperature_setting: Optional[Dict[str, Any]] = None,
    ) -> None:
        """Updates a specified pool schedule. Seam applies the change to the pool or spa right away if it affects the heating now. A client session for a customer can update only the pool schedules that it created. A pool schedule that a reservation automation created follows its reservation and cannot be updated.

        :param pool_schedule_id: ID of the pool schedule that you want to update.

        :param ends_at: Date and time at which Seam stops heating for this schedule, in `ISO 8601 <https://www.iso.org/iso-8601-date-and-time-format.html>`_ format.

        :param name: Name of the pool schedule.

        :param pool_schedule_key: Your key for the pool schedule.

        :param starts_at: Date and time at which Seam starts heating the water, in `ISO 8601 <https://www.iso.org/iso-8601-date-and-time-format.html>`_ format.

        :param temperature_setting: Temperature setting that Seam applies during the schedule.
        """
        json_payload: Dict[str, Any] = {}

        if pool_schedule_id is not None:
            json_payload["pool_schedule_id"] = pool_schedule_id
        if ends_at is not None:
            json_payload["ends_at"] = ends_at
        if name is not None:
            json_payload["name"] = name
        if pool_schedule_key is not None:
            json_payload["pool_schedule_key"] = pool_schedule_key
        if starts_at is not None:
            json_payload["starts_at"] = starts_at
        if temperature_setting is not None:
            json_payload["temperature_setting"] = temperature_setting
        self.client.patch("/pools/schedules/update", json=json_payload)

        return None


class AsyncPoolsSchedules(AbstractAsyncPoolsSchedules):
    def __init__(self, client: AsyncSeamHttpClient, defaults: Dict[str, Any]):
        self.client = client
        self.defaults = defaults

    @route_metadata(
        path="/pools/schedules/create",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    async def create(
        self,
        *,
        device_id: str,
        ends_at: str,
        starts_at: str,
        temperature_setting: Dict[str, Any],
        name: Optional[str] = None,
        pool_schedule_key: Optional[str] = None,
    ) -> PoolSchedule:
        """Creates a pool schedule, which heats specified pool or spa water to a set point from ``starts_at`` until ``ends_at``. When the schedule ends, Seam turns the heating off unless another schedule is active. When schedules on the same water overlap, Seam heats to the highest set point among them. The set point must be within the range reported by the device's ``properties.min_heating_set_point_*`` and ``properties.max_heating_set_point_*`` fields.

        :param device_id: ID of the device for the pool or spa water that the schedule heats.

        :param ends_at: Date and time at which Seam stops heating for this schedule, in `ISO 8601 <https://www.iso.org/iso-8601-date-and-time-format.html>`_ format.

        :param starts_at: Date and time at which Seam starts heating the water, in `ISO 8601 <https://www.iso.org/iso-8601-date-and-time-format.html>`_ format. Heating can take hours, so set this early enough for the water to reach the set point.

        :param temperature_setting: Temperature setting that Seam applies during the schedule.

        :param name: Name of the pool schedule.

        :param pool_schedule_key: Your key for the pool schedule, for example the ID of the reservation it heats the pool for. Use it to find the schedule with ``/pools/schedules/list``.

        :returns: OK"""
        json_payload: Dict[str, Any] = {}

        if device_id is not None:
            json_payload["device_id"] = device_id
        if ends_at is not None:
            json_payload["ends_at"] = ends_at
        if starts_at is not None:
            json_payload["starts_at"] = starts_at
        if temperature_setting is not None:
            json_payload["temperature_setting"] = temperature_setting
        if name is not None:
            json_payload["name"] = name
        if pool_schedule_key is not None:
            json_payload["pool_schedule_key"] = pool_schedule_key
        res = await self.client.post("/pools/schedules/create", json=json_payload)

        return PoolSchedule.from_dict(
            unwrap(res, "pool_schedule", "/pools/schedules/create")
        )

    @route_metadata(
        path="/pools/schedules/delete",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    async def delete(self, *, pool_schedule_id: str) -> None:
        """Deletes a specified pool schedule. If the schedule is active, Seam turns the heating off right away unless another schedule is active. A client session for a customer can delete only the pool schedules that it created. A pool schedule that a reservation automation created follows its reservation and cannot be deleted.

        :param pool_schedule_id: ID of the pool schedule that you want to delete."""
        params: Dict[str, Any] = {}

        if pool_schedule_id is not None:
            params["pool_schedule_id"] = pool_schedule_id
        await self.client.delete("/pools/schedules/delete", params=params)

        return None

    @route_metadata(
        path="/pools/schedules/get",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    async def get(self, *, pool_schedule_id: str) -> PoolSchedule:
        """Returns a specified pool schedule.

        :param pool_schedule_id: ID of the pool schedule that you want to get.

        :returns: OK"""
        params: Dict[str, Any] = {}

        if pool_schedule_id is not None:
            params["pool_schedule_id"] = pool_schedule_id
        res = await self.client.get("/pools/schedules/get", params=params)

        return PoolSchedule.from_dict(
            unwrap(res, "pool_schedule", "/pools/schedules/get")
        )

    @route_metadata(
        path="/pools/schedules/list",
        at_least_one_parameter_names=(),
        has_pagination=True,
    )
    async def list(
        self,
        *,
        device_ids: Optional[List[str]] = None,
        limit: Optional[int] = None,
        page_cursor: Optional[Union[str, Null]] = None,
        pool_schedule_key: Optional[str] = None,
    ) -> List[PoolSchedule]:
        """Returns a list of pool schedules, newest first.

        :param device_ids: IDs of the pool or spa devices for which you want to list schedules.

        :param limit: Maximum number of records to return per page.

        :param page_cursor: Identifies the specific page of results to return, obtained from the previous page's ``next_page_cursor``.

        :param pool_schedule_key: Key of the pool schedules that you want to list.

        :returns: OK"""
        params: Dict[str, Any] = {}

        if device_ids is not None:
            params["device_ids"] = device_ids
        if limit is not None:
            params["limit"] = limit
        if page_cursor is not None:
            params["page_cursor"] = page_cursor
        if pool_schedule_key is not None:
            params["pool_schedule_key"] = pool_schedule_key
        res = await self.client.get("/pools/schedules/list", params=params)

        return PaginatedList(
            [
                PoolSchedule.from_dict(item)
                for item in unwrap_list(res, "pool_schedules", "/pools/schedules/list")
            ],
            pagination=res.get("pagination"),
        )

    @route_metadata(
        path="/pools/schedules/update",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    async def update(
        self,
        *,
        pool_schedule_id: str,
        ends_at: Optional[str] = None,
        name: Optional[str] = None,
        pool_schedule_key: Optional[str] = None,
        starts_at: Optional[str] = None,
        temperature_setting: Optional[Dict[str, Any]] = None,
    ) -> None:
        """Updates a specified pool schedule. Seam applies the change to the pool or spa right away if it affects the heating now. A client session for a customer can update only the pool schedules that it created. A pool schedule that a reservation automation created follows its reservation and cannot be updated.

        :param pool_schedule_id: ID of the pool schedule that you want to update.

        :param ends_at: Date and time at which Seam stops heating for this schedule, in `ISO 8601 <https://www.iso.org/iso-8601-date-and-time-format.html>`_ format.

        :param name: Name of the pool schedule.

        :param pool_schedule_key: Your key for the pool schedule.

        :param starts_at: Date and time at which Seam starts heating the water, in `ISO 8601 <https://www.iso.org/iso-8601-date-and-time-format.html>`_ format.

        :param temperature_setting: Temperature setting that Seam applies during the schedule.
        """
        json_payload: Dict[str, Any] = {}

        if pool_schedule_id is not None:
            json_payload["pool_schedule_id"] = pool_schedule_id
        if ends_at is not None:
            json_payload["ends_at"] = ends_at
        if name is not None:
            json_payload["name"] = name
        if pool_schedule_key is not None:
            json_payload["pool_schedule_key"] = pool_schedule_key
        if starts_at is not None:
            json_payload["starts_at"] = starts_at
        if temperature_setting is not None:
            json_payload["temperature_setting"] = temperature_setting
        await self.client.patch("/pools/schedules/update", json=json_payload)

        return None
