from typing import Optional, Any, List, Dict, Literal, Union
import abc
from ..client import SeamHttpClient, AsyncSeamHttpClient
from ..route import route_metadata
from ..resources import ActionAttempt, action_attempt_from_dict
from .cameras_live_views import (
    AbstractCamerasLiveViews,
    CamerasLiveViews,
    AbstractAsyncCamerasLiveViews,
    AsyncCamerasLiveViews,
)
from ..modules.action_attempts import (
    resolve_action_attempt,
    resolve_action_attempt_async,
)
from ..response import unwrap


class AbstractCameras(abc.ABC):

    @property
    @abc.abstractmethod
    def live_views(self) -> AbstractCamerasLiveViews:
        raise NotImplementedError()

    @abc.abstractmethod
    def get_clip(
        self,
        *,
        event_id: str,
        wait_for_action_attempt: Optional[Union[bool, Dict[str, float]]] = None,
    ) -> ActionAttempt:
        """Retrieves a short video clip captured for a camera event. Use the returned action attempt to track provider-hosted media retrieval.

        :param event_id: ID of the camera event whose clip you want to retrieve.

        :param wait_for_action_attempt: Whether, and for how long, to wait for the action attempt to finish.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    def get_image(
        self,
        *,
        event_id: str,
        wait_for_action_attempt: Optional[Union[bool, Dict[str, float]]] = None,
    ) -> ActionAttempt:
        """Retrieves a representative still image captured for a camera event. Use the returned action attempt to track provider-hosted media retrieval.

        :param event_id: ID of the camera event whose image you want to retrieve.

        :param wait_for_action_attempt: Whether, and for how long, to wait for the action attempt to finish.

        :returns: OK"""
        raise NotImplementedError()


class AbstractAsyncCameras(abc.ABC):

    @property
    @abc.abstractmethod
    def live_views(self) -> AbstractAsyncCamerasLiveViews:
        raise NotImplementedError()

    @abc.abstractmethod
    async def get_clip(
        self,
        *,
        event_id: str,
        wait_for_action_attempt: Optional[Union[bool, Dict[str, float]]] = None,
    ) -> ActionAttempt:
        """Retrieves a short video clip captured for a camera event. Use the returned action attempt to track provider-hosted media retrieval.

        :param event_id: ID of the camera event whose clip you want to retrieve.

        :param wait_for_action_attempt: Whether, and for how long, to wait for the action attempt to finish.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    async def get_image(
        self,
        *,
        event_id: str,
        wait_for_action_attempt: Optional[Union[bool, Dict[str, float]]] = None,
    ) -> ActionAttempt:
        """Retrieves a representative still image captured for a camera event. Use the returned action attempt to track provider-hosted media retrieval.

        :param event_id: ID of the camera event whose image you want to retrieve.

        :param wait_for_action_attempt: Whether, and for how long, to wait for the action attempt to finish.

        :returns: OK"""
        raise NotImplementedError()


class Cameras(AbstractCameras):
    def __init__(self, client: SeamHttpClient, defaults: Dict[str, Any]):
        self.client = client
        self.defaults = defaults
        self._live_views = CamerasLiveViews(client=client, defaults=defaults)

    @property
    def live_views(self) -> CamerasLiveViews:
        return self._live_views

    @route_metadata(
        path="/cameras/get_clip", at_least_one_parameter_names=(), has_pagination=False
    )
    def get_clip(
        self,
        *,
        event_id: str,
        wait_for_action_attempt: Optional[Union[bool, Dict[str, float]]] = None,
    ) -> ActionAttempt:
        """Retrieves a short video clip captured for a camera event. Use the returned action attempt to track provider-hosted media retrieval.

        :param event_id: ID of the camera event whose clip you want to retrieve.

        :param wait_for_action_attempt: Whether, and for how long, to wait for the action attempt to finish.

        :returns: OK"""
        json_payload: Dict[str, Any] = {}

        if event_id is not None:
            json_payload["event_id"] = event_id
        res = self.client.post("/cameras/get_clip", json=json_payload)

        wait_for_action_attempt = (
            self.defaults.get("wait_for_action_attempt")
            if wait_for_action_attempt is None
            else wait_for_action_attempt
        )

        return resolve_action_attempt(
            client=self.client,
            action_attempt=action_attempt_from_dict(
                unwrap(res, "action_attempt", "/cameras/get_clip")
            ),
            wait_for_action_attempt=wait_for_action_attempt,
        )

    @route_metadata(
        path="/cameras/get_image", at_least_one_parameter_names=(), has_pagination=False
    )
    def get_image(
        self,
        *,
        event_id: str,
        wait_for_action_attempt: Optional[Union[bool, Dict[str, float]]] = None,
    ) -> ActionAttempt:
        """Retrieves a representative still image captured for a camera event. Use the returned action attempt to track provider-hosted media retrieval.

        :param event_id: ID of the camera event whose image you want to retrieve.

        :param wait_for_action_attempt: Whether, and for how long, to wait for the action attempt to finish.

        :returns: OK"""
        json_payload: Dict[str, Any] = {}

        if event_id is not None:
            json_payload["event_id"] = event_id
        res = self.client.post("/cameras/get_image", json=json_payload)

        wait_for_action_attempt = (
            self.defaults.get("wait_for_action_attempt")
            if wait_for_action_attempt is None
            else wait_for_action_attempt
        )

        return resolve_action_attempt(
            client=self.client,
            action_attempt=action_attempt_from_dict(
                unwrap(res, "action_attempt", "/cameras/get_image")
            ),
            wait_for_action_attempt=wait_for_action_attempt,
        )


class AsyncCameras(AbstractAsyncCameras):
    def __init__(self, client: AsyncSeamHttpClient, defaults: Dict[str, Any]):
        self.client = client
        self.defaults = defaults
        self._live_views = AsyncCamerasLiveViews(client=client, defaults=defaults)

    @property
    def live_views(self) -> AsyncCamerasLiveViews:
        return self._live_views

    @route_metadata(
        path="/cameras/get_clip", at_least_one_parameter_names=(), has_pagination=False
    )
    async def get_clip(
        self,
        *,
        event_id: str,
        wait_for_action_attempt: Optional[Union[bool, Dict[str, float]]] = None,
    ) -> ActionAttempt:
        """Retrieves a short video clip captured for a camera event. Use the returned action attempt to track provider-hosted media retrieval.

        :param event_id: ID of the camera event whose clip you want to retrieve.

        :param wait_for_action_attempt: Whether, and for how long, to wait for the action attempt to finish.

        :returns: OK"""
        json_payload: Dict[str, Any] = {}

        if event_id is not None:
            json_payload["event_id"] = event_id
        res = await self.client.post("/cameras/get_clip", json=json_payload)

        wait_for_action_attempt = (
            self.defaults.get("wait_for_action_attempt")
            if wait_for_action_attempt is None
            else wait_for_action_attempt
        )

        return await resolve_action_attempt_async(
            client=self.client,
            action_attempt=action_attempt_from_dict(
                unwrap(res, "action_attempt", "/cameras/get_clip")
            ),
            wait_for_action_attempt=wait_for_action_attempt,
        )

    @route_metadata(
        path="/cameras/get_image", at_least_one_parameter_names=(), has_pagination=False
    )
    async def get_image(
        self,
        *,
        event_id: str,
        wait_for_action_attempt: Optional[Union[bool, Dict[str, float]]] = None,
    ) -> ActionAttempt:
        """Retrieves a representative still image captured for a camera event. Use the returned action attempt to track provider-hosted media retrieval.

        :param event_id: ID of the camera event whose image you want to retrieve.

        :param wait_for_action_attempt: Whether, and for how long, to wait for the action attempt to finish.

        :returns: OK"""
        json_payload: Dict[str, Any] = {}

        if event_id is not None:
            json_payload["event_id"] = event_id
        res = await self.client.post("/cameras/get_image", json=json_payload)

        wait_for_action_attempt = (
            self.defaults.get("wait_for_action_attempt")
            if wait_for_action_attempt is None
            else wait_for_action_attempt
        )

        return await resolve_action_attempt_async(
            client=self.client,
            action_attempt=action_attempt_from_dict(
                unwrap(res, "action_attempt", "/cameras/get_image")
            ),
            wait_for_action_attempt=wait_for_action_attempt,
        )
