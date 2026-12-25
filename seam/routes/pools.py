from typing import Optional, Any, List, Dict, Literal, Union
import abc
from ..client import SeamHttpClient, AsyncSeamHttpClient
from ..route import route_metadata
from ..resources import ActionAttempt, Device, action_attempt_from_dict
from .pools_schedules import (
    AbstractPoolsSchedules,
    PoolsSchedules,
    AbstractAsyncPoolsSchedules,
    AsyncPoolsSchedules,
)
from ..modules.action_attempts import (
    resolve_action_attempt,
    resolve_action_attempt_async,
)
from ..response import unwrap
from ..response import unwrap_list


class AbstractPools(abc.ABC):

    @property
    @abc.abstractmethod
    def schedules(self) -> AbstractPoolsSchedules:
        raise NotImplementedError()

    @abc.abstractmethod
    def heat(
        self,
        *,
        device_id: str,
        heating_set_point_celsius: Optional[float] = None,
        heating_set_point_fahrenheit: Optional[float] = None,
        will_start_circulation: Optional[bool] = None,
        wait_for_action_attempt: Optional[Union[bool, Dict[str, float]]] = None,
    ) -> ActionAttempt:
        """Requests heating of specified pool or spa water to a set point. The set point must be within the range reported by the device's ``properties.min_heating_set_point_*`` and ``properties.max_heating_set_point_*`` fields. The returned action attempt stays ``pending`` until the pool controller reports the requested state back, and fails with ``temperature_setting_not_confirmed`` if it never does. To check whether the water supports temperature control, use ``device.can_control_temperature``. While heating is on and the water is not circulating, the device carries a ``water_not_circulating`` warning, because the heater cannot heat water that is not flowing through it.

        :param device_id: ID of the device for the pool or spa water that you want to heat.

        :param heating_set_point_celsius: Target water temperature in °C. Provide exactly one of ``heating_set_point_celsius`` and ``heating_set_point_fahrenheit``.

        :param heating_set_point_fahrenheit: Target water temperature in °F. Provide exactly one of ``heating_set_point_celsius`` and ``heating_set_point_fahrenheit``.

        :param will_start_circulation: Indicates whether Seam starts water circulation if the water is not circulating when heating is requested. A heater only heats water that is flowing through it. Seam asks the pool controller to stop the circulation that it started once the water reaches the set point, heating is turned off, or 72 hours pass, and never stops circulation that it did not start. If the controller is offline, Seam sends the stop when it reconnects. Seam starts circulation only when it handles this request; if circulation stops later, Seam does not start it again. Not every pool or spa supports this: the request fails with ``start_circulation_not_supported`` if Seam cannot start circulation for the water.

        :param wait_for_action_attempt: Whether, and for how long, to wait for the action attempt to finish.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    def list(
        self,
        *,
        connect_webview_id: Optional[str] = None,
        connected_account_id: Optional[str] = None,
        customer_key: Optional[str] = None,
        device_type: Optional[
            Literal[
                "hayward_pool_controller",
                "jandy_pool_controller",
                "pentair_pool_controller",
                "hayward_pool",
                "jandy_pool",
                "pentair_pool",
            ]
        ] = None,
        device_types: Optional[
            List[
                Literal[
                    "hayward_pool_controller",
                    "jandy_pool_controller",
                    "pentair_pool_controller",
                    "hayward_pool",
                    "jandy_pool",
                    "pentair_pool",
                ]
            ]
        ] = None,
    ) -> List[Device]:
        """Returns a list of all pool controllers, pools, and spas. Each controller lists its pools and spas in ``child_device_ids``, and each pool or spa carries its controller in ``parent_device_id``.

        :param connect_webview_id: ID of the Connect Webview for which you want to list devices.

        :param connected_account_id: ID of the connected account for which you want to list devices.

        :param customer_key: Customer key for which you want to list devices.

        :param device_type: Device type by which you want to filter pool devices.

        :param device_types: Array of device types by which you want to filter pool devices.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    def turn_off(
        self,
        *,
        device_id: str,
        temperature_controller_mode: Optional[Literal["off"]] = None,
        wait_for_action_attempt: Optional[Union[bool, Dict[str, float]]] = None,
    ) -> ActionAttempt:
        """Turns off equipment that Seam controls for specified pool or spa water. To turn off only the temperature controller, pass ``temperature_controller_mode: "off"``. If you omit every equipment option, Seam turns off all equipment that it controls for the water. Seam controls only the temperature controller today, so both requests do the same thing, but a request without options will also turn off any equipment that Seam adds control of later, such as lights. The set point is left unchanged. The returned action attempt stays ``pending`` until the pool controller reports temperature control as off, and fails with ``temperature_setting_not_confirmed`` if it never does. To check whether the water supports temperature control, use ``device.can_control_temperature``.

        :param device_id: ID of the device for the pool or spa water that you want to turn off.

        :param temperature_controller_mode: Pass ``off`` to turn off the temperature controller of the water. If you omit every equipment option, Seam turns off all equipment that it controls for the water.

        :param wait_for_action_attempt: Whether, and for how long, to wait for the action attempt to finish.

        :returns: OK"""
        raise NotImplementedError()


class AbstractAsyncPools(abc.ABC):

    @property
    @abc.abstractmethod
    def schedules(self) -> AbstractAsyncPoolsSchedules:
        raise NotImplementedError()

    @abc.abstractmethod
    async def heat(
        self,
        *,
        device_id: str,
        heating_set_point_celsius: Optional[float] = None,
        heating_set_point_fahrenheit: Optional[float] = None,
        will_start_circulation: Optional[bool] = None,
        wait_for_action_attempt: Optional[Union[bool, Dict[str, float]]] = None,
    ) -> ActionAttempt:
        """Requests heating of specified pool or spa water to a set point. The set point must be within the range reported by the device's ``properties.min_heating_set_point_*`` and ``properties.max_heating_set_point_*`` fields. The returned action attempt stays ``pending`` until the pool controller reports the requested state back, and fails with ``temperature_setting_not_confirmed`` if it never does. To check whether the water supports temperature control, use ``device.can_control_temperature``. While heating is on and the water is not circulating, the device carries a ``water_not_circulating`` warning, because the heater cannot heat water that is not flowing through it.

        :param device_id: ID of the device for the pool or spa water that you want to heat.

        :param heating_set_point_celsius: Target water temperature in °C. Provide exactly one of ``heating_set_point_celsius`` and ``heating_set_point_fahrenheit``.

        :param heating_set_point_fahrenheit: Target water temperature in °F. Provide exactly one of ``heating_set_point_celsius`` and ``heating_set_point_fahrenheit``.

        :param will_start_circulation: Indicates whether Seam starts water circulation if the water is not circulating when heating is requested. A heater only heats water that is flowing through it. Seam asks the pool controller to stop the circulation that it started once the water reaches the set point, heating is turned off, or 72 hours pass, and never stops circulation that it did not start. If the controller is offline, Seam sends the stop when it reconnects. Seam starts circulation only when it handles this request; if circulation stops later, Seam does not start it again. Not every pool or spa supports this: the request fails with ``start_circulation_not_supported`` if Seam cannot start circulation for the water.

        :param wait_for_action_attempt: Whether, and for how long, to wait for the action attempt to finish.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    async def list(
        self,
        *,
        connect_webview_id: Optional[str] = None,
        connected_account_id: Optional[str] = None,
        customer_key: Optional[str] = None,
        device_type: Optional[
            Literal[
                "hayward_pool_controller",
                "jandy_pool_controller",
                "pentair_pool_controller",
                "hayward_pool",
                "jandy_pool",
                "pentair_pool",
            ]
        ] = None,
        device_types: Optional[
            List[
                Literal[
                    "hayward_pool_controller",
                    "jandy_pool_controller",
                    "pentair_pool_controller",
                    "hayward_pool",
                    "jandy_pool",
                    "pentair_pool",
                ]
            ]
        ] = None,
    ) -> List[Device]:
        """Returns a list of all pool controllers, pools, and spas. Each controller lists its pools and spas in ``child_device_ids``, and each pool or spa carries its controller in ``parent_device_id``.

        :param connect_webview_id: ID of the Connect Webview for which you want to list devices.

        :param connected_account_id: ID of the connected account for which you want to list devices.

        :param customer_key: Customer key for which you want to list devices.

        :param device_type: Device type by which you want to filter pool devices.

        :param device_types: Array of device types by which you want to filter pool devices.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    async def turn_off(
        self,
        *,
        device_id: str,
        temperature_controller_mode: Optional[Literal["off"]] = None,
        wait_for_action_attempt: Optional[Union[bool, Dict[str, float]]] = None,
    ) -> ActionAttempt:
        """Turns off equipment that Seam controls for specified pool or spa water. To turn off only the temperature controller, pass ``temperature_controller_mode: "off"``. If you omit every equipment option, Seam turns off all equipment that it controls for the water. Seam controls only the temperature controller today, so both requests do the same thing, but a request without options will also turn off any equipment that Seam adds control of later, such as lights. The set point is left unchanged. The returned action attempt stays ``pending`` until the pool controller reports temperature control as off, and fails with ``temperature_setting_not_confirmed`` if it never does. To check whether the water supports temperature control, use ``device.can_control_temperature``.

        :param device_id: ID of the device for the pool or spa water that you want to turn off.

        :param temperature_controller_mode: Pass ``off`` to turn off the temperature controller of the water. If you omit every equipment option, Seam turns off all equipment that it controls for the water.

        :param wait_for_action_attempt: Whether, and for how long, to wait for the action attempt to finish.

        :returns: OK"""
        raise NotImplementedError()


class Pools(AbstractPools):
    def __init__(self, client: SeamHttpClient, defaults: Dict[str, Any]):
        self.client = client
        self.defaults = defaults
        self._schedules = PoolsSchedules(client=client, defaults=defaults)

    @property
    def schedules(self) -> PoolsSchedules:
        return self._schedules

    @route_metadata(
        path="/pools/heat", at_least_one_parameter_names=(), has_pagination=False
    )
    def heat(
        self,
        *,
        device_id: str,
        heating_set_point_celsius: Optional[float] = None,
        heating_set_point_fahrenheit: Optional[float] = None,
        will_start_circulation: Optional[bool] = None,
        wait_for_action_attempt: Optional[Union[bool, Dict[str, float]]] = None,
    ) -> ActionAttempt:
        """Requests heating of specified pool or spa water to a set point. The set point must be within the range reported by the device's ``properties.min_heating_set_point_*`` and ``properties.max_heating_set_point_*`` fields. The returned action attempt stays ``pending`` until the pool controller reports the requested state back, and fails with ``temperature_setting_not_confirmed`` if it never does. To check whether the water supports temperature control, use ``device.can_control_temperature``. While heating is on and the water is not circulating, the device carries a ``water_not_circulating`` warning, because the heater cannot heat water that is not flowing through it.

        :param device_id: ID of the device for the pool or spa water that you want to heat.

        :param heating_set_point_celsius: Target water temperature in °C. Provide exactly one of ``heating_set_point_celsius`` and ``heating_set_point_fahrenheit``.

        :param heating_set_point_fahrenheit: Target water temperature in °F. Provide exactly one of ``heating_set_point_celsius`` and ``heating_set_point_fahrenheit``.

        :param will_start_circulation: Indicates whether Seam starts water circulation if the water is not circulating when heating is requested. A heater only heats water that is flowing through it. Seam asks the pool controller to stop the circulation that it started once the water reaches the set point, heating is turned off, or 72 hours pass, and never stops circulation that it did not start. If the controller is offline, Seam sends the stop when it reconnects. Seam starts circulation only when it handles this request; if circulation stops later, Seam does not start it again. Not every pool or spa supports this: the request fails with ``start_circulation_not_supported`` if Seam cannot start circulation for the water.

        :param wait_for_action_attempt: Whether, and for how long, to wait for the action attempt to finish.

        :returns: OK"""
        json_payload: Dict[str, Any] = {}

        if device_id is not None:
            json_payload["device_id"] = device_id
        if heating_set_point_celsius is not None:
            json_payload["heating_set_point_celsius"] = heating_set_point_celsius
        if heating_set_point_fahrenheit is not None:
            json_payload["heating_set_point_fahrenheit"] = heating_set_point_fahrenheit
        if will_start_circulation is not None:
            json_payload["will_start_circulation"] = will_start_circulation
        res = self.client.post("/pools/heat", json=json_payload)

        wait_for_action_attempt = (
            self.defaults.get("wait_for_action_attempt")
            if wait_for_action_attempt is None
            else wait_for_action_attempt
        )

        return resolve_action_attempt(
            client=self.client,
            action_attempt=action_attempt_from_dict(
                unwrap(res, "action_attempt", "/pools/heat")
            ),
            wait_for_action_attempt=wait_for_action_attempt,
        )

    @route_metadata(
        path="/pools/list", at_least_one_parameter_names=(), has_pagination=False
    )
    def list(
        self,
        *,
        connect_webview_id: Optional[str] = None,
        connected_account_id: Optional[str] = None,
        customer_key: Optional[str] = None,
        device_type: Optional[
            Literal[
                "hayward_pool_controller",
                "jandy_pool_controller",
                "pentair_pool_controller",
                "hayward_pool",
                "jandy_pool",
                "pentair_pool",
            ]
        ] = None,
        device_types: Optional[
            List[
                Literal[
                    "hayward_pool_controller",
                    "jandy_pool_controller",
                    "pentair_pool_controller",
                    "hayward_pool",
                    "jandy_pool",
                    "pentair_pool",
                ]
            ]
        ] = None,
    ) -> List[Device]:
        """Returns a list of all pool controllers, pools, and spas. Each controller lists its pools and spas in ``child_device_ids``, and each pool or spa carries its controller in ``parent_device_id``.

        :param connect_webview_id: ID of the Connect Webview for which you want to list devices.

        :param connected_account_id: ID of the connected account for which you want to list devices.

        :param customer_key: Customer key for which you want to list devices.

        :param device_type: Device type by which you want to filter pool devices.

        :param device_types: Array of device types by which you want to filter pool devices.

        :returns: OK"""
        params: Dict[str, Any] = {}

        if connect_webview_id is not None:
            params["connect_webview_id"] = connect_webview_id
        if connected_account_id is not None:
            params["connected_account_id"] = connected_account_id
        if customer_key is not None:
            params["customer_key"] = customer_key
        if device_type is not None:
            params["device_type"] = device_type
        if device_types is not None:
            params["device_types"] = device_types
        res = self.client.get("/pools/list", params=params)

        return [
            Device.from_dict(item)
            for item in unwrap_list(res, "devices", "/pools/list")
        ]

    @route_metadata(
        path="/pools/turn_off", at_least_one_parameter_names=(), has_pagination=False
    )
    def turn_off(
        self,
        *,
        device_id: str,
        temperature_controller_mode: Optional[Literal["off"]] = None,
        wait_for_action_attempt: Optional[Union[bool, Dict[str, float]]] = None,
    ) -> ActionAttempt:
        """Turns off equipment that Seam controls for specified pool or spa water. To turn off only the temperature controller, pass ``temperature_controller_mode: "off"``. If you omit every equipment option, Seam turns off all equipment that it controls for the water. Seam controls only the temperature controller today, so both requests do the same thing, but a request without options will also turn off any equipment that Seam adds control of later, such as lights. The set point is left unchanged. The returned action attempt stays ``pending`` until the pool controller reports temperature control as off, and fails with ``temperature_setting_not_confirmed`` if it never does. To check whether the water supports temperature control, use ``device.can_control_temperature``.

        :param device_id: ID of the device for the pool or spa water that you want to turn off.

        :param temperature_controller_mode: Pass ``off`` to turn off the temperature controller of the water. If you omit every equipment option, Seam turns off all equipment that it controls for the water.

        :param wait_for_action_attempt: Whether, and for how long, to wait for the action attempt to finish.

        :returns: OK"""
        json_payload: Dict[str, Any] = {}

        if device_id is not None:
            json_payload["device_id"] = device_id
        if temperature_controller_mode is not None:
            json_payload["temperature_controller_mode"] = temperature_controller_mode
        res = self.client.post("/pools/turn_off", json=json_payload)

        wait_for_action_attempt = (
            self.defaults.get("wait_for_action_attempt")
            if wait_for_action_attempt is None
            else wait_for_action_attempt
        )

        return resolve_action_attempt(
            client=self.client,
            action_attempt=action_attempt_from_dict(
                unwrap(res, "action_attempt", "/pools/turn_off")
            ),
            wait_for_action_attempt=wait_for_action_attempt,
        )


class AsyncPools(AbstractAsyncPools):
    def __init__(self, client: AsyncSeamHttpClient, defaults: Dict[str, Any]):
        self.client = client
        self.defaults = defaults
        self._schedules = AsyncPoolsSchedules(client=client, defaults=defaults)

    @property
    def schedules(self) -> AsyncPoolsSchedules:
        return self._schedules

    @route_metadata(
        path="/pools/heat", at_least_one_parameter_names=(), has_pagination=False
    )
    async def heat(
        self,
        *,
        device_id: str,
        heating_set_point_celsius: Optional[float] = None,
        heating_set_point_fahrenheit: Optional[float] = None,
        will_start_circulation: Optional[bool] = None,
        wait_for_action_attempt: Optional[Union[bool, Dict[str, float]]] = None,
    ) -> ActionAttempt:
        """Requests heating of specified pool or spa water to a set point. The set point must be within the range reported by the device's ``properties.min_heating_set_point_*`` and ``properties.max_heating_set_point_*`` fields. The returned action attempt stays ``pending`` until the pool controller reports the requested state back, and fails with ``temperature_setting_not_confirmed`` if it never does. To check whether the water supports temperature control, use ``device.can_control_temperature``. While heating is on and the water is not circulating, the device carries a ``water_not_circulating`` warning, because the heater cannot heat water that is not flowing through it.

        :param device_id: ID of the device for the pool or spa water that you want to heat.

        :param heating_set_point_celsius: Target water temperature in °C. Provide exactly one of ``heating_set_point_celsius`` and ``heating_set_point_fahrenheit``.

        :param heating_set_point_fahrenheit: Target water temperature in °F. Provide exactly one of ``heating_set_point_celsius`` and ``heating_set_point_fahrenheit``.

        :param will_start_circulation: Indicates whether Seam starts water circulation if the water is not circulating when heating is requested. A heater only heats water that is flowing through it. Seam asks the pool controller to stop the circulation that it started once the water reaches the set point, heating is turned off, or 72 hours pass, and never stops circulation that it did not start. If the controller is offline, Seam sends the stop when it reconnects. Seam starts circulation only when it handles this request; if circulation stops later, Seam does not start it again. Not every pool or spa supports this: the request fails with ``start_circulation_not_supported`` if Seam cannot start circulation for the water.

        :param wait_for_action_attempt: Whether, and for how long, to wait for the action attempt to finish.

        :returns: OK"""
        json_payload: Dict[str, Any] = {}

        if device_id is not None:
            json_payload["device_id"] = device_id
        if heating_set_point_celsius is not None:
            json_payload["heating_set_point_celsius"] = heating_set_point_celsius
        if heating_set_point_fahrenheit is not None:
            json_payload["heating_set_point_fahrenheit"] = heating_set_point_fahrenheit
        if will_start_circulation is not None:
            json_payload["will_start_circulation"] = will_start_circulation
        res = await self.client.post("/pools/heat", json=json_payload)

        wait_for_action_attempt = (
            self.defaults.get("wait_for_action_attempt")
            if wait_for_action_attempt is None
            else wait_for_action_attempt
        )

        return await resolve_action_attempt_async(
            client=self.client,
            action_attempt=action_attempt_from_dict(
                unwrap(res, "action_attempt", "/pools/heat")
            ),
            wait_for_action_attempt=wait_for_action_attempt,
        )

    @route_metadata(
        path="/pools/list", at_least_one_parameter_names=(), has_pagination=False
    )
    async def list(
        self,
        *,
        connect_webview_id: Optional[str] = None,
        connected_account_id: Optional[str] = None,
        customer_key: Optional[str] = None,
        device_type: Optional[
            Literal[
                "hayward_pool_controller",
                "jandy_pool_controller",
                "pentair_pool_controller",
                "hayward_pool",
                "jandy_pool",
                "pentair_pool",
            ]
        ] = None,
        device_types: Optional[
            List[
                Literal[
                    "hayward_pool_controller",
                    "jandy_pool_controller",
                    "pentair_pool_controller",
                    "hayward_pool",
                    "jandy_pool",
                    "pentair_pool",
                ]
            ]
        ] = None,
    ) -> List[Device]:
        """Returns a list of all pool controllers, pools, and spas. Each controller lists its pools and spas in ``child_device_ids``, and each pool or spa carries its controller in ``parent_device_id``.

        :param connect_webview_id: ID of the Connect Webview for which you want to list devices.

        :param connected_account_id: ID of the connected account for which you want to list devices.

        :param customer_key: Customer key for which you want to list devices.

        :param device_type: Device type by which you want to filter pool devices.

        :param device_types: Array of device types by which you want to filter pool devices.

        :returns: OK"""
        params: Dict[str, Any] = {}

        if connect_webview_id is not None:
            params["connect_webview_id"] = connect_webview_id
        if connected_account_id is not None:
            params["connected_account_id"] = connected_account_id
        if customer_key is not None:
            params["customer_key"] = customer_key
        if device_type is not None:
            params["device_type"] = device_type
        if device_types is not None:
            params["device_types"] = device_types
        res = await self.client.get("/pools/list", params=params)

        return [
            Device.from_dict(item)
            for item in unwrap_list(res, "devices", "/pools/list")
        ]

    @route_metadata(
        path="/pools/turn_off", at_least_one_parameter_names=(), has_pagination=False
    )
    async def turn_off(
        self,
        *,
        device_id: str,
        temperature_controller_mode: Optional[Literal["off"]] = None,
        wait_for_action_attempt: Optional[Union[bool, Dict[str, float]]] = None,
    ) -> ActionAttempt:
        """Turns off equipment that Seam controls for specified pool or spa water. To turn off only the temperature controller, pass ``temperature_controller_mode: "off"``. If you omit every equipment option, Seam turns off all equipment that it controls for the water. Seam controls only the temperature controller today, so both requests do the same thing, but a request without options will also turn off any equipment that Seam adds control of later, such as lights. The set point is left unchanged. The returned action attempt stays ``pending`` until the pool controller reports temperature control as off, and fails with ``temperature_setting_not_confirmed`` if it never does. To check whether the water supports temperature control, use ``device.can_control_temperature``.

        :param device_id: ID of the device for the pool or spa water that you want to turn off.

        :param temperature_controller_mode: Pass ``off`` to turn off the temperature controller of the water. If you omit every equipment option, Seam turns off all equipment that it controls for the water.

        :param wait_for_action_attempt: Whether, and for how long, to wait for the action attempt to finish.

        :returns: OK"""
        json_payload: Dict[str, Any] = {}

        if device_id is not None:
            json_payload["device_id"] = device_id
        if temperature_controller_mode is not None:
            json_payload["temperature_controller_mode"] = temperature_controller_mode
        res = await self.client.post("/pools/turn_off", json=json_payload)

        wait_for_action_attempt = (
            self.defaults.get("wait_for_action_attempt")
            if wait_for_action_attempt is None
            else wait_for_action_attempt
        )

        return await resolve_action_attempt_async(
            client=self.client,
            action_attempt=action_attempt_from_dict(
                unwrap(res, "action_attempt", "/pools/turn_off")
            ),
            wait_for_action_attempt=wait_for_action_attempt,
        )
