from typing import Optional, Any, List, Dict, Literal, Union
import abc
from ..client import SeamHttpClient, AsyncSeamHttpClient
from ..route import route_metadata
from ..resources import NoiseThreshold
from ..response import unwrap
from ..response import unwrap_list


class AbstractNoiseSensorsNoiseThresholds(abc.ABC):

    @abc.abstractmethod
    def create(
        self,
        *,
        device_id: str,
        ends_daily_at: str,
        starts_daily_at: str,
        name: Optional[str] = None,
        noise_threshold_decibels: Optional[float] = None,
        noise_threshold_nrs: Optional[float] = None,
    ) -> NoiseThreshold:
        """Creates a new `noise threshold <https://www.seam.co/docs/capability-guides/noise-sensors/configure-noise-threshold-settings>`_ for a `noise sensor <https://www.seam.co/docs/capability-guides/noise-sensors>`_. Thresholds represent the limits of noise tolerated at a property, which can be customized for each hour of the day. Each device has its own default thresholds, but you can use the Seam API to modify them.

        For Minut sensors, Seam does not change thresholds that Minut manages through a noise preset, which can be shared across homes. If the home of the sensor is assigned a noise preset, the request fails with a ``noise_threshold_managed_by_noise_profile`` error; edit the noise preset in the Minut app instead. If Seam cannot check which noise preset applies to the home of the sensor, the request fails with a ``noise_profile_assignment_unverified`` error and nothing is changed; try again.

        :param device_id: ID of the device for which you want to create a noise threshold.

        :param ends_daily_at: Time at which the new noise threshold should become inactive daily.

        :param starts_daily_at: Time at which the new noise threshold should become active daily.

        :param name: Name of the new noise threshold.

        :param noise_threshold_decibels: Noise level in decibels for the new noise threshold.

        :param noise_threshold_nrs: Noise level in Noiseaware Noise Risk Score (NRS) for the new noise threshold. This parameter is only relevant for `Noiseaware sensors <https://www.seam.co/docs/device-and-system-integration-guides/noiseaware-sensors>`_.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    def delete(self, *, device_id: str, noise_threshold_id: str) -> None:
        """Deletes a `noise threshold <https://www.seam.co/docs/capability-guides/noise-sensors/configure-noise-threshold-settings>`_ from a `noise sensor <https://www.seam.co/docs/capability-guides/noise-sensors>`_.

        For Minut sensors, Seam does not change thresholds that Minut manages through a noise preset, which can be shared across homes. If the home of the sensor is assigned a noise preset, the request fails with a ``noise_threshold_managed_by_noise_profile`` error; edit the noise preset in the Minut app instead. If Minut answers but Seam cannot tell which noise preset applies to the home of the sensor, the request fails with a ``noise_profile_assignment_unverified`` error and nothing is changed; try again. If Seam cannot complete the check, for example because Minut does not answer in time, Seam queues the action attempt, which can still end with either error.

        :param device_id: ID of the device that contains the noise threshold that you want to delete.

        :param noise_threshold_id: ID of the noise threshold that you want to delete."""
        raise NotImplementedError()

    @abc.abstractmethod
    def get(self, *, noise_threshold_id: str) -> NoiseThreshold:
        """Returns a specified `noise threshold <https://www.seam.co/docs/capability-guides/noise-sensors/configure-noise-threshold-settings>`_ for a `noise sensor <https://www.seam.co/docs/capability-guides/noise-sensors>`_.

        :param noise_threshold_id: ID of the noise threshold that you want to get.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    def list(self, *, device_id: str) -> List[NoiseThreshold]:
        """Returns a list of all `noise thresholds <https://www.seam.co/docs/capability-guides/noise-sensors/configure-noise-threshold-settings>`_ for a `noise sensor <https://www.seam.co/docs/capability-guides/noise-sensors>`_.

        :param device_id: ID of the device for which you want to list noise thresholds.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    def update(
        self,
        *,
        device_id: str,
        noise_threshold_id: str,
        ends_daily_at: Optional[str] = None,
        name: Optional[str] = None,
        noise_threshold_decibels: Optional[float] = None,
        noise_threshold_nrs: Optional[float] = None,
        starts_daily_at: Optional[str] = None,
    ) -> None:
        """Updates a `noise threshold <https://www.seam.co/docs/capability-guides/noise-sensors/configure-noise-threshold-settings>`_ for a `noise sensor <https://www.seam.co/docs/capability-guides/noise-sensors>`_.

        For Minut sensors, Seam does not change thresholds that Minut manages through a noise preset, which can be shared across homes. If the home of the sensor is assigned a noise preset, the request fails with a ``noise_threshold_managed_by_noise_profile`` error; edit the noise preset in the Minut app instead. If Minut answers but Seam cannot tell which noise preset applies to the home of the sensor, the request fails with a ``noise_profile_assignment_unverified`` error and nothing is changed; try again. If Seam cannot complete the check, for example because Minut does not answer in time, Seam queues the action attempt, which can still end with either error.

        :param device_id: ID of the device that contains the noise threshold that you want to update.

        :param noise_threshold_id: ID of the noise threshold that you want to update.

        :param ends_daily_at: Time at which the noise threshold should become inactive daily.

        :param name: Name of the noise threshold that you want to update.

        :param noise_threshold_decibels: Noise level in decibels for the noise threshold.

        :param noise_threshold_nrs: Noise level in Noiseaware Noise Risk Score (NRS) for the noise threshold. This parameter is only relevant for `Noiseaware sensors <https://www.seam.co/docs/device-and-system-integration-guides/noiseaware-sensors>`_.

        :param starts_daily_at: Time at which the noise threshold should become active daily.
        """
        raise NotImplementedError()


class AbstractAsyncNoiseSensorsNoiseThresholds(abc.ABC):

    @abc.abstractmethod
    async def create(
        self,
        *,
        device_id: str,
        ends_daily_at: str,
        starts_daily_at: str,
        name: Optional[str] = None,
        noise_threshold_decibels: Optional[float] = None,
        noise_threshold_nrs: Optional[float] = None,
    ) -> NoiseThreshold:
        """Creates a new `noise threshold <https://www.seam.co/docs/capability-guides/noise-sensors/configure-noise-threshold-settings>`_ for a `noise sensor <https://www.seam.co/docs/capability-guides/noise-sensors>`_. Thresholds represent the limits of noise tolerated at a property, which can be customized for each hour of the day. Each device has its own default thresholds, but you can use the Seam API to modify them.

        For Minut sensors, Seam does not change thresholds that Minut manages through a noise preset, which can be shared across homes. If the home of the sensor is assigned a noise preset, the request fails with a ``noise_threshold_managed_by_noise_profile`` error; edit the noise preset in the Minut app instead. If Seam cannot check which noise preset applies to the home of the sensor, the request fails with a ``noise_profile_assignment_unverified`` error and nothing is changed; try again.

        :param device_id: ID of the device for which you want to create a noise threshold.

        :param ends_daily_at: Time at which the new noise threshold should become inactive daily.

        :param starts_daily_at: Time at which the new noise threshold should become active daily.

        :param name: Name of the new noise threshold.

        :param noise_threshold_decibels: Noise level in decibels for the new noise threshold.

        :param noise_threshold_nrs: Noise level in Noiseaware Noise Risk Score (NRS) for the new noise threshold. This parameter is only relevant for `Noiseaware sensors <https://www.seam.co/docs/device-and-system-integration-guides/noiseaware-sensors>`_.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    async def delete(self, *, device_id: str, noise_threshold_id: str) -> None:
        """Deletes a `noise threshold <https://www.seam.co/docs/capability-guides/noise-sensors/configure-noise-threshold-settings>`_ from a `noise sensor <https://www.seam.co/docs/capability-guides/noise-sensors>`_.

        For Minut sensors, Seam does not change thresholds that Minut manages through a noise preset, which can be shared across homes. If the home of the sensor is assigned a noise preset, the request fails with a ``noise_threshold_managed_by_noise_profile`` error; edit the noise preset in the Minut app instead. If Minut answers but Seam cannot tell which noise preset applies to the home of the sensor, the request fails with a ``noise_profile_assignment_unverified`` error and nothing is changed; try again. If Seam cannot complete the check, for example because Minut does not answer in time, Seam queues the action attempt, which can still end with either error.

        :param device_id: ID of the device that contains the noise threshold that you want to delete.

        :param noise_threshold_id: ID of the noise threshold that you want to delete."""
        raise NotImplementedError()

    @abc.abstractmethod
    async def get(self, *, noise_threshold_id: str) -> NoiseThreshold:
        """Returns a specified `noise threshold <https://www.seam.co/docs/capability-guides/noise-sensors/configure-noise-threshold-settings>`_ for a `noise sensor <https://www.seam.co/docs/capability-guides/noise-sensors>`_.

        :param noise_threshold_id: ID of the noise threshold that you want to get.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    async def list(self, *, device_id: str) -> List[NoiseThreshold]:
        """Returns a list of all `noise thresholds <https://www.seam.co/docs/capability-guides/noise-sensors/configure-noise-threshold-settings>`_ for a `noise sensor <https://www.seam.co/docs/capability-guides/noise-sensors>`_.

        :param device_id: ID of the device for which you want to list noise thresholds.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    async def update(
        self,
        *,
        device_id: str,
        noise_threshold_id: str,
        ends_daily_at: Optional[str] = None,
        name: Optional[str] = None,
        noise_threshold_decibels: Optional[float] = None,
        noise_threshold_nrs: Optional[float] = None,
        starts_daily_at: Optional[str] = None,
    ) -> None:
        """Updates a `noise threshold <https://www.seam.co/docs/capability-guides/noise-sensors/configure-noise-threshold-settings>`_ for a `noise sensor <https://www.seam.co/docs/capability-guides/noise-sensors>`_.

        For Minut sensors, Seam does not change thresholds that Minut manages through a noise preset, which can be shared across homes. If the home of the sensor is assigned a noise preset, the request fails with a ``noise_threshold_managed_by_noise_profile`` error; edit the noise preset in the Minut app instead. If Minut answers but Seam cannot tell which noise preset applies to the home of the sensor, the request fails with a ``noise_profile_assignment_unverified`` error and nothing is changed; try again. If Seam cannot complete the check, for example because Minut does not answer in time, Seam queues the action attempt, which can still end with either error.

        :param device_id: ID of the device that contains the noise threshold that you want to update.

        :param noise_threshold_id: ID of the noise threshold that you want to update.

        :param ends_daily_at: Time at which the noise threshold should become inactive daily.

        :param name: Name of the noise threshold that you want to update.

        :param noise_threshold_decibels: Noise level in decibels for the noise threshold.

        :param noise_threshold_nrs: Noise level in Noiseaware Noise Risk Score (NRS) for the noise threshold. This parameter is only relevant for `Noiseaware sensors <https://www.seam.co/docs/device-and-system-integration-guides/noiseaware-sensors>`_.

        :param starts_daily_at: Time at which the noise threshold should become active daily.
        """
        raise NotImplementedError()


class NoiseSensorsNoiseThresholds(AbstractNoiseSensorsNoiseThresholds):
    def __init__(self, client: SeamHttpClient, defaults: Dict[str, Any]):
        self.client = client
        self.defaults = defaults

    @route_metadata(
        path="/noise_sensors/noise_thresholds/create",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    def create(
        self,
        *,
        device_id: str,
        ends_daily_at: str,
        starts_daily_at: str,
        name: Optional[str] = None,
        noise_threshold_decibels: Optional[float] = None,
        noise_threshold_nrs: Optional[float] = None,
    ) -> NoiseThreshold:
        """Creates a new `noise threshold <https://www.seam.co/docs/capability-guides/noise-sensors/configure-noise-threshold-settings>`_ for a `noise sensor <https://www.seam.co/docs/capability-guides/noise-sensors>`_. Thresholds represent the limits of noise tolerated at a property, which can be customized for each hour of the day. Each device has its own default thresholds, but you can use the Seam API to modify them.

        For Minut sensors, Seam does not change thresholds that Minut manages through a noise preset, which can be shared across homes. If the home of the sensor is assigned a noise preset, the request fails with a ``noise_threshold_managed_by_noise_profile`` error; edit the noise preset in the Minut app instead. If Seam cannot check which noise preset applies to the home of the sensor, the request fails with a ``noise_profile_assignment_unverified`` error and nothing is changed; try again.

        :param device_id: ID of the device for which you want to create a noise threshold.

        :param ends_daily_at: Time at which the new noise threshold should become inactive daily.

        :param starts_daily_at: Time at which the new noise threshold should become active daily.

        :param name: Name of the new noise threshold.

        :param noise_threshold_decibels: Noise level in decibels for the new noise threshold.

        :param noise_threshold_nrs: Noise level in Noiseaware Noise Risk Score (NRS) for the new noise threshold. This parameter is only relevant for `Noiseaware sensors <https://www.seam.co/docs/device-and-system-integration-guides/noiseaware-sensors>`_.

        :returns: OK"""
        json_payload: Dict[str, Any] = {}

        if device_id is not None:
            json_payload["device_id"] = device_id
        if ends_daily_at is not None:
            json_payload["ends_daily_at"] = ends_daily_at
        if starts_daily_at is not None:
            json_payload["starts_daily_at"] = starts_daily_at
        if name is not None:
            json_payload["name"] = name
        if noise_threshold_decibels is not None:
            json_payload["noise_threshold_decibels"] = noise_threshold_decibels
        if noise_threshold_nrs is not None:
            json_payload["noise_threshold_nrs"] = noise_threshold_nrs
        res = self.client.post(
            "/noise_sensors/noise_thresholds/create", json=json_payload
        )

        return NoiseThreshold.from_dict(
            unwrap(res, "noise_threshold", "/noise_sensors/noise_thresholds/create")
        )

    @route_metadata(
        path="/noise_sensors/noise_thresholds/delete",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    def delete(self, *, device_id: str, noise_threshold_id: str) -> None:
        """Deletes a `noise threshold <https://www.seam.co/docs/capability-guides/noise-sensors/configure-noise-threshold-settings>`_ from a `noise sensor <https://www.seam.co/docs/capability-guides/noise-sensors>`_.

        For Minut sensors, Seam does not change thresholds that Minut manages through a noise preset, which can be shared across homes. If the home of the sensor is assigned a noise preset, the request fails with a ``noise_threshold_managed_by_noise_profile`` error; edit the noise preset in the Minut app instead. If Minut answers but Seam cannot tell which noise preset applies to the home of the sensor, the request fails with a ``noise_profile_assignment_unverified`` error and nothing is changed; try again. If Seam cannot complete the check, for example because Minut does not answer in time, Seam queues the action attempt, which can still end with either error.

        :param device_id: ID of the device that contains the noise threshold that you want to delete.

        :param noise_threshold_id: ID of the noise threshold that you want to delete."""
        params: Dict[str, Any] = {}

        if device_id is not None:
            params["device_id"] = device_id
        if noise_threshold_id is not None:
            params["noise_threshold_id"] = noise_threshold_id
        self.client.delete("/noise_sensors/noise_thresholds/delete", params=params)

        return None

    @route_metadata(
        path="/noise_sensors/noise_thresholds/get",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    def get(self, *, noise_threshold_id: str) -> NoiseThreshold:
        """Returns a specified `noise threshold <https://www.seam.co/docs/capability-guides/noise-sensors/configure-noise-threshold-settings>`_ for a `noise sensor <https://www.seam.co/docs/capability-guides/noise-sensors>`_.

        :param noise_threshold_id: ID of the noise threshold that you want to get.

        :returns: OK"""
        params: Dict[str, Any] = {}

        if noise_threshold_id is not None:
            params["noise_threshold_id"] = noise_threshold_id
        res = self.client.get("/noise_sensors/noise_thresholds/get", params=params)

        return NoiseThreshold.from_dict(
            unwrap(res, "noise_threshold", "/noise_sensors/noise_thresholds/get")
        )

    @route_metadata(
        path="/noise_sensors/noise_thresholds/list",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    def list(self, *, device_id: str) -> List[NoiseThreshold]:
        """Returns a list of all `noise thresholds <https://www.seam.co/docs/capability-guides/noise-sensors/configure-noise-threshold-settings>`_ for a `noise sensor <https://www.seam.co/docs/capability-guides/noise-sensors>`_.

        :param device_id: ID of the device for which you want to list noise thresholds.

        :returns: OK"""
        params: Dict[str, Any] = {}

        if device_id is not None:
            params["device_id"] = device_id
        res = self.client.get("/noise_sensors/noise_thresholds/list", params=params)

        return [
            NoiseThreshold.from_dict(item)
            for item in unwrap_list(
                res, "noise_thresholds", "/noise_sensors/noise_thresholds/list"
            )
        ]

    @route_metadata(
        path="/noise_sensors/noise_thresholds/update",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    def update(
        self,
        *,
        device_id: str,
        noise_threshold_id: str,
        ends_daily_at: Optional[str] = None,
        name: Optional[str] = None,
        noise_threshold_decibels: Optional[float] = None,
        noise_threshold_nrs: Optional[float] = None,
        starts_daily_at: Optional[str] = None,
    ) -> None:
        """Updates a `noise threshold <https://www.seam.co/docs/capability-guides/noise-sensors/configure-noise-threshold-settings>`_ for a `noise sensor <https://www.seam.co/docs/capability-guides/noise-sensors>`_.

        For Minut sensors, Seam does not change thresholds that Minut manages through a noise preset, which can be shared across homes. If the home of the sensor is assigned a noise preset, the request fails with a ``noise_threshold_managed_by_noise_profile`` error; edit the noise preset in the Minut app instead. If Minut answers but Seam cannot tell which noise preset applies to the home of the sensor, the request fails with a ``noise_profile_assignment_unverified`` error and nothing is changed; try again. If Seam cannot complete the check, for example because Minut does not answer in time, Seam queues the action attempt, which can still end with either error.

        :param device_id: ID of the device that contains the noise threshold that you want to update.

        :param noise_threshold_id: ID of the noise threshold that you want to update.

        :param ends_daily_at: Time at which the noise threshold should become inactive daily.

        :param name: Name of the noise threshold that you want to update.

        :param noise_threshold_decibels: Noise level in decibels for the noise threshold.

        :param noise_threshold_nrs: Noise level in Noiseaware Noise Risk Score (NRS) for the noise threshold. This parameter is only relevant for `Noiseaware sensors <https://www.seam.co/docs/device-and-system-integration-guides/noiseaware-sensors>`_.

        :param starts_daily_at: Time at which the noise threshold should become active daily.
        """
        json_payload: Dict[str, Any] = {}

        if device_id is not None:
            json_payload["device_id"] = device_id
        if noise_threshold_id is not None:
            json_payload["noise_threshold_id"] = noise_threshold_id
        if ends_daily_at is not None:
            json_payload["ends_daily_at"] = ends_daily_at
        if name is not None:
            json_payload["name"] = name
        if noise_threshold_decibels is not None:
            json_payload["noise_threshold_decibels"] = noise_threshold_decibels
        if noise_threshold_nrs is not None:
            json_payload["noise_threshold_nrs"] = noise_threshold_nrs
        if starts_daily_at is not None:
            json_payload["starts_daily_at"] = starts_daily_at
        self.client.patch("/noise_sensors/noise_thresholds/update", json=json_payload)

        return None


class AsyncNoiseSensorsNoiseThresholds(AbstractAsyncNoiseSensorsNoiseThresholds):
    def __init__(self, client: AsyncSeamHttpClient, defaults: Dict[str, Any]):
        self.client = client
        self.defaults = defaults

    @route_metadata(
        path="/noise_sensors/noise_thresholds/create",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    async def create(
        self,
        *,
        device_id: str,
        ends_daily_at: str,
        starts_daily_at: str,
        name: Optional[str] = None,
        noise_threshold_decibels: Optional[float] = None,
        noise_threshold_nrs: Optional[float] = None,
    ) -> NoiseThreshold:
        """Creates a new `noise threshold <https://www.seam.co/docs/capability-guides/noise-sensors/configure-noise-threshold-settings>`_ for a `noise sensor <https://www.seam.co/docs/capability-guides/noise-sensors>`_. Thresholds represent the limits of noise tolerated at a property, which can be customized for each hour of the day. Each device has its own default thresholds, but you can use the Seam API to modify them.

        For Minut sensors, Seam does not change thresholds that Minut manages through a noise preset, which can be shared across homes. If the home of the sensor is assigned a noise preset, the request fails with a ``noise_threshold_managed_by_noise_profile`` error; edit the noise preset in the Minut app instead. If Seam cannot check which noise preset applies to the home of the sensor, the request fails with a ``noise_profile_assignment_unverified`` error and nothing is changed; try again.

        :param device_id: ID of the device for which you want to create a noise threshold.

        :param ends_daily_at: Time at which the new noise threshold should become inactive daily.

        :param starts_daily_at: Time at which the new noise threshold should become active daily.

        :param name: Name of the new noise threshold.

        :param noise_threshold_decibels: Noise level in decibels for the new noise threshold.

        :param noise_threshold_nrs: Noise level in Noiseaware Noise Risk Score (NRS) for the new noise threshold. This parameter is only relevant for `Noiseaware sensors <https://www.seam.co/docs/device-and-system-integration-guides/noiseaware-sensors>`_.

        :returns: OK"""
        json_payload: Dict[str, Any] = {}

        if device_id is not None:
            json_payload["device_id"] = device_id
        if ends_daily_at is not None:
            json_payload["ends_daily_at"] = ends_daily_at
        if starts_daily_at is not None:
            json_payload["starts_daily_at"] = starts_daily_at
        if name is not None:
            json_payload["name"] = name
        if noise_threshold_decibels is not None:
            json_payload["noise_threshold_decibels"] = noise_threshold_decibels
        if noise_threshold_nrs is not None:
            json_payload["noise_threshold_nrs"] = noise_threshold_nrs
        res = await self.client.post(
            "/noise_sensors/noise_thresholds/create", json=json_payload
        )

        return NoiseThreshold.from_dict(
            unwrap(res, "noise_threshold", "/noise_sensors/noise_thresholds/create")
        )

    @route_metadata(
        path="/noise_sensors/noise_thresholds/delete",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    async def delete(self, *, device_id: str, noise_threshold_id: str) -> None:
        """Deletes a `noise threshold <https://www.seam.co/docs/capability-guides/noise-sensors/configure-noise-threshold-settings>`_ from a `noise sensor <https://www.seam.co/docs/capability-guides/noise-sensors>`_.

        For Minut sensors, Seam does not change thresholds that Minut manages through a noise preset, which can be shared across homes. If the home of the sensor is assigned a noise preset, the request fails with a ``noise_threshold_managed_by_noise_profile`` error; edit the noise preset in the Minut app instead. If Minut answers but Seam cannot tell which noise preset applies to the home of the sensor, the request fails with a ``noise_profile_assignment_unverified`` error and nothing is changed; try again. If Seam cannot complete the check, for example because Minut does not answer in time, Seam queues the action attempt, which can still end with either error.

        :param device_id: ID of the device that contains the noise threshold that you want to delete.

        :param noise_threshold_id: ID of the noise threshold that you want to delete."""
        params: Dict[str, Any] = {}

        if device_id is not None:
            params["device_id"] = device_id
        if noise_threshold_id is not None:
            params["noise_threshold_id"] = noise_threshold_id
        await self.client.delete(
            "/noise_sensors/noise_thresholds/delete", params=params
        )

        return None

    @route_metadata(
        path="/noise_sensors/noise_thresholds/get",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    async def get(self, *, noise_threshold_id: str) -> NoiseThreshold:
        """Returns a specified `noise threshold <https://www.seam.co/docs/capability-guides/noise-sensors/configure-noise-threshold-settings>`_ for a `noise sensor <https://www.seam.co/docs/capability-guides/noise-sensors>`_.

        :param noise_threshold_id: ID of the noise threshold that you want to get.

        :returns: OK"""
        params: Dict[str, Any] = {}

        if noise_threshold_id is not None:
            params["noise_threshold_id"] = noise_threshold_id
        res = await self.client.get(
            "/noise_sensors/noise_thresholds/get", params=params
        )

        return NoiseThreshold.from_dict(
            unwrap(res, "noise_threshold", "/noise_sensors/noise_thresholds/get")
        )

    @route_metadata(
        path="/noise_sensors/noise_thresholds/list",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    async def list(self, *, device_id: str) -> List[NoiseThreshold]:
        """Returns a list of all `noise thresholds <https://www.seam.co/docs/capability-guides/noise-sensors/configure-noise-threshold-settings>`_ for a `noise sensor <https://www.seam.co/docs/capability-guides/noise-sensors>`_.

        :param device_id: ID of the device for which you want to list noise thresholds.

        :returns: OK"""
        params: Dict[str, Any] = {}

        if device_id is not None:
            params["device_id"] = device_id
        res = await self.client.get(
            "/noise_sensors/noise_thresholds/list", params=params
        )

        return [
            NoiseThreshold.from_dict(item)
            for item in unwrap_list(
                res, "noise_thresholds", "/noise_sensors/noise_thresholds/list"
            )
        ]

    @route_metadata(
        path="/noise_sensors/noise_thresholds/update",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    async def update(
        self,
        *,
        device_id: str,
        noise_threshold_id: str,
        ends_daily_at: Optional[str] = None,
        name: Optional[str] = None,
        noise_threshold_decibels: Optional[float] = None,
        noise_threshold_nrs: Optional[float] = None,
        starts_daily_at: Optional[str] = None,
    ) -> None:
        """Updates a `noise threshold <https://www.seam.co/docs/capability-guides/noise-sensors/configure-noise-threshold-settings>`_ for a `noise sensor <https://www.seam.co/docs/capability-guides/noise-sensors>`_.

        For Minut sensors, Seam does not change thresholds that Minut manages through a noise preset, which can be shared across homes. If the home of the sensor is assigned a noise preset, the request fails with a ``noise_threshold_managed_by_noise_profile`` error; edit the noise preset in the Minut app instead. If Minut answers but Seam cannot tell which noise preset applies to the home of the sensor, the request fails with a ``noise_profile_assignment_unverified`` error and nothing is changed; try again. If Seam cannot complete the check, for example because Minut does not answer in time, Seam queues the action attempt, which can still end with either error.

        :param device_id: ID of the device that contains the noise threshold that you want to update.

        :param noise_threshold_id: ID of the noise threshold that you want to update.

        :param ends_daily_at: Time at which the noise threshold should become inactive daily.

        :param name: Name of the noise threshold that you want to update.

        :param noise_threshold_decibels: Noise level in decibels for the noise threshold.

        :param noise_threshold_nrs: Noise level in Noiseaware Noise Risk Score (NRS) for the noise threshold. This parameter is only relevant for `Noiseaware sensors <https://www.seam.co/docs/device-and-system-integration-guides/noiseaware-sensors>`_.

        :param starts_daily_at: Time at which the noise threshold should become active daily.
        """
        json_payload: Dict[str, Any] = {}

        if device_id is not None:
            json_payload["device_id"] = device_id
        if noise_threshold_id is not None:
            json_payload["noise_threshold_id"] = noise_threshold_id
        if ends_daily_at is not None:
            json_payload["ends_daily_at"] = ends_daily_at
        if name is not None:
            json_payload["name"] = name
        if noise_threshold_decibels is not None:
            json_payload["noise_threshold_decibels"] = noise_threshold_decibels
        if noise_threshold_nrs is not None:
            json_payload["noise_threshold_nrs"] = noise_threshold_nrs
        if starts_daily_at is not None:
            json_payload["starts_daily_at"] = starts_daily_at
        await self.client.patch(
            "/noise_sensors/noise_thresholds/update", json=json_payload
        )

        return None
