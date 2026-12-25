from typing import Optional, Any, List, Dict, Literal, Union
import abc
from ..client import SeamHttpClient, AsyncSeamHttpClient
from ..route import route_metadata
from ..null import Null
from ..resources import ConnectWebview
from ..response import unwrap
from ..response import unwrap_list
from ..pagination import PaginatedList


class AbstractConnectWebviews(abc.ABC):

    @abc.abstractmethod
    def create(
        self,
        *,
        accepted_capabilities: Optional[
            List[
                Literal[
                    "lock",
                    "thermostat",
                    "noise_sensor",
                    "access_control",
                    "camera",
                    "speaker",
                    "pool",
                ]
            ]
        ] = None,
        accepted_providers: Optional[
            List[
                Literal[
                    "hotek",
                    "dormakaba_community",
                    "legic_connect",
                    "akuvox",
                    "august",
                    "avigilon_alta",
                    "brivo",
                    "butterflymx",
                    "schlage",
                    "smartthings",
                    "yale",
                    "yale_access",
                    "yale_home",
                    "genie",
                    "doorking",
                    "salto",
                    "salto_ks",
                    "salto_ks_accept",
                    "lockly",
                    "ttlock",
                    "linear",
                    "noiseaware",
                    "nuki",
                    "igloo",
                    "kwikset",
                    "minut",
                    "my_2n",
                    "controlbyweb",
                    "nest",
                    "igloohome",
                    "ecobee",
                    "four_suites",
                    "dormakaba_oracode",
                    "dormakaba_oracode_iho",
                    "dormakaba_lyazon",
                    "pti",
                    "wyze",
                    "seam_passport",
                    "visionline",
                    "assa_abloy_credential_service",
                    "tedee",
                    "honeywell_resideo",
                    "honeywell_tcc",
                    "nexia",
                    "trane_home",
                    "american_standard_home",
                    "mysa",
                    "first_alert",
                    "latch",
                    "akiles",
                    "assa_abloy_vostio",
                    "assa_abloy_vostio_credential_service",
                    "tado",
                    "salto_space",
                    "sensi",
                    "sensibo",
                    "cielo",
                    "keynest",
                    "korelock",
                    "keyincode",
                    "dormakaba_ambiance",
                    "ultraloq",
                    "yacan",
                    "dusaw",
                    "sifely",
                    "thirty_three_lock",
                    "ring",
                    "tapo",
                    "arlo",
                    "reolink",
                    "unifi_protect",
                    "yale_connect",
                    "alertify",
                    "ical",
                    "lodgify",
                    "hostaway",
                    "guesty",
                    "acuity_scheduling",
                    "omnitec",
                    "kisi",
                    "aqara",
                    "eufy",
                    "sonos",
                    "hayward_omnilogic",
                    "jandy_iaqualink",
                    "pentair_intellicenter",
                    "hikvision_terminal",
                    "hikvision_camera",
                    "hikvision_nvr",
                    "tuya",
                    "hid_cm",
                    "google_nest",
                    "hikvision",
                    "slack",
                ]
            ]
        ] = None,
        automatically_manage_new_devices: Optional[bool] = None,
        custom_metadata: Optional[Dict[str, Union[str, bool]]] = None,
        custom_redirect_failure_url: Optional[str] = None,
        custom_redirect_url: Optional[str] = None,
        customer_key: Optional[str] = None,
        excluded_providers: Optional[List[str]] = None,
        provider_category: Optional[
            Literal[
                "stable",
                "consumer_smartlocks",
                "beta",
                "thermostats",
                "noise_sensors",
                "access_control_systems",
                "cameras",
                "pools",
                "connectors",
                "internal_beta",
            ]
        ] = None,
        wait_for_device_creation: Optional[bool] = None,
    ) -> ConnectWebview:
        """Creates a new `Connect Webview <https://www.seam.co/docs/core-concepts/connect-webviews>`_.

        To enable a user to connect their devices or systems to Seam, they must sign in to their device or system account. To enable a user to sign in, you create a ``connect_webview``. After creating the Connect Webview, you receive a URL that you can use to display the visual component of this Connect Webview for your user. You can open an iframe or new window to display the Connect Webview.

        You should make a new ``connect_webview`` for each unique login request. Each ``connect_webview`` tracks the user that signed in with it. You receive an error if you reuse a Connect Webview for the same user twice or if you use the same Connect Webview for multiple users.

        See also: `Connect Webview Process <https://www.seam.co/docs/core-concepts/connect-webviews/connect-webview-process>`_.

        :param accepted_capabilities: List of accepted device capabilities that restrict the types of devices that can be connected through the Connect Webview. If not provided, defaults will be determined based on the accepted providers.

        :param accepted_providers: Deprecated: Will be removed. Use ``provider_category`` to choose which providers the Connect Webview shows. Accepted device provider keys as an alternative to ``provider_category``. Use this parameter to specify accepted providers explicitly. To list all provider keys, use ```/devices/list_device_providers`` <https://www.seam.co/docs/api/devices/list_device_providers>`_ with no filters.

        :param automatically_manage_new_devices: Indicates whether newly-added devices should appear as `managed devices <https://www.seam.co/docs/core-concepts/devices/managed-and-unmanaged-devices>`_. See also: `Customize the Behavior Settings of Your Connect Webviews <https://www.seam.co/docs/core-concepts/connect-webviews/customizing-connect-webviews#customize-the-behavior-settings-of-your-connect-webviews>`_.

        :param custom_metadata: Custom metadata that you want to associate with the Connect Webview. Supports up to 50 JSON key:value pairs, with key names up to 40 characters long that cannot contain a period (.). `Adding custom metadata to a Connect Webview <https://www.seam.co/docs/core-concepts/connect-webviews/attaching-custom-data-to-the-connect-webview>`_ enables you to store custom information, like customer details or internal IDs from your application. The custom metadata is then transferred to any `connected accounts <https://www.seam.co/docs/core-concepts/connected-accounts>`_ that were connected using the Connect Webview, making it easy to find and filter these resources in your `workspace <https://www.seam.co/docs/core-concepts/workspaces>`_. You can also `filter Connect Webviews by custom metadata <https://www.seam.co/docs/core-concepts/connect-webviews/filtering-connect-webviews-by-custom-metadata>`_. Set a key to ``null`` or to an empty string to remove that key from the custom metadata.

        :param custom_redirect_failure_url: Alternative URL that you want to redirect the user to on an error. If you do not set this parameter, the Connect Webview falls back to the ``custom_redirect_url``.

        :param custom_redirect_url: URL that you want to redirect the user to after the provider login is complete.

        :param customer_key: Associate the Connect Webview, the connected account, and all resources under the connected account with a customer. If the connected account already exists, it will be associated with the customer. If the connected account already exists, but is already associated with a customer, the Connect Webview will show an error.

        :param excluded_providers: Deprecated: Will be removed. Use ``provider_category`` to choose which providers the Connect Webview shows. List of provider keys to exclude from the Connect Webview. These providers will not be shown when the user tries to connect an account.

        :param provider_category: Specifies the category of providers that you want to include. To list all providers within a category, use ```/devices/list_device_providers`` <https://www.seam.co/docs/api/devices/list_device_providers>`_ with the desired ``provider_category`` filter.

        :param wait_for_device_creation: Indicates whether Seam should finish syncing all devices in a newly-connected account before completing the associated Connect Webview. See also: `Customize the Behavior Settings of Your Connect Webviews <https://www.seam.co/docs/core-concepts/connect-webviews/customizing-connect-webviews#customize-the-behavior-settings-of-your-connect-webviews>`_.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    def delete(self, *, connect_webview_id: str) -> None:
        """Deletes a `Connect Webview <https://www.seam.co/docs/core-concepts/connect-webviews>`_.

        You do not need to delete a Connect Webview once a user completes it. Instead, you can simply ignore completed Connect Webviews.

        :param connect_webview_id: ID of the Connect Webview that you want to delete."""
        raise NotImplementedError()

    @abc.abstractmethod
    def get(self, *, connect_webview_id: str) -> ConnectWebview:
        """Returns a specified `Connect Webview <https://www.seam.co/docs/core-concepts/connect-webviews>`_.

        Unless you're using a ``custom_redirect_url``, you should poll a newly-created ``connect_webview`` to find out if the user has signed in or to get details about what devices they've connected.

        :param connect_webview_id: ID of the Connect Webview that you want to get.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    def list(
        self,
        *,
        custom_metadata_has: Optional[Dict[str, Union[str, bool]]] = None,
        customer_key: Optional[str] = None,
        limit: Optional[float] = None,
        page_cursor: Optional[Union[str, Null]] = None,
        search: Optional[str] = None,
        user_identifier_key: Optional[str] = None,
    ) -> List[ConnectWebview]:
        """Returns a list of all `Connect Webviews <https://www.seam.co/docs/core-concepts/connect-webviews>`_.

        :param custom_metadata_has: Custom metadata pairs by which you want to `filter Connect Webviews <https://www.seam.co/docs/core-concepts/connect-webviews/filtering-connect-webviews-by-custom-metadata>`_. Returns Connect Webviews with ``custom_metadata`` that contains all of the provided key:value pairs. Key names cannot contain a period (.). Specify ``null`` to match a key that is unset. A key given an empty string is omitted from the filter.

        :param customer_key: Customer key for which you want to list connect webviews.

        :param limit: Maximum number of records to return per page.

        :param page_cursor: Identifies the specific page of results to return, obtained from the previous page's ``next_page_cursor``.

        :param search: String for which to search. Filters returned Connect Webviews to include all records that satisfy a partial match using ``connect_webview_id``, ``accepted_providers``, ``custom_metadata``, or ``customer_key``.

        :param user_identifier_key: Your user ID for the user by which you want to filter Connect Webviews.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    def reconnect(
        self,
        *,
        connected_account_id: str,
        custom_redirect_failure_url: Optional[str] = None,
        custom_redirect_url: Optional[str] = None,
    ) -> ConnectWebview:
        """Creates a new `Connect Webview <https://www.seam.co/docs/core-concepts/connect-webviews>`_ that lets a user sign in again to the provider of an existing `connected account <https://www.seam.co/docs/core-concepts/connected-accounts>`_, for example after the account was disconnected.

        The Connect Webview opens directly on the connected account's provider and is associated with the connected account's customer. When the user signs in to the same provider account, Seam reconnects the existing connected account instead of creating a new one.

        :param connected_account_id: ID of the connected account that you want to reconnect.

        :param custom_redirect_failure_url: Alternative URL that you want to redirect the user to on an error. If you do not set this parameter, the Connect Webview falls back to the ``custom_redirect_url``.

        :param custom_redirect_url: URL that you want to redirect the user to after the provider login is complete.

        :returns: OK"""
        raise NotImplementedError()


class AbstractAsyncConnectWebviews(abc.ABC):

    @abc.abstractmethod
    async def create(
        self,
        *,
        accepted_capabilities: Optional[
            List[
                Literal[
                    "lock",
                    "thermostat",
                    "noise_sensor",
                    "access_control",
                    "camera",
                    "speaker",
                    "pool",
                ]
            ]
        ] = None,
        accepted_providers: Optional[
            List[
                Literal[
                    "hotek",
                    "dormakaba_community",
                    "legic_connect",
                    "akuvox",
                    "august",
                    "avigilon_alta",
                    "brivo",
                    "butterflymx",
                    "schlage",
                    "smartthings",
                    "yale",
                    "yale_access",
                    "yale_home",
                    "genie",
                    "doorking",
                    "salto",
                    "salto_ks",
                    "salto_ks_accept",
                    "lockly",
                    "ttlock",
                    "linear",
                    "noiseaware",
                    "nuki",
                    "igloo",
                    "kwikset",
                    "minut",
                    "my_2n",
                    "controlbyweb",
                    "nest",
                    "igloohome",
                    "ecobee",
                    "four_suites",
                    "dormakaba_oracode",
                    "dormakaba_oracode_iho",
                    "dormakaba_lyazon",
                    "pti",
                    "wyze",
                    "seam_passport",
                    "visionline",
                    "assa_abloy_credential_service",
                    "tedee",
                    "honeywell_resideo",
                    "honeywell_tcc",
                    "nexia",
                    "trane_home",
                    "american_standard_home",
                    "mysa",
                    "first_alert",
                    "latch",
                    "akiles",
                    "assa_abloy_vostio",
                    "assa_abloy_vostio_credential_service",
                    "tado",
                    "salto_space",
                    "sensi",
                    "sensibo",
                    "cielo",
                    "keynest",
                    "korelock",
                    "keyincode",
                    "dormakaba_ambiance",
                    "ultraloq",
                    "yacan",
                    "dusaw",
                    "sifely",
                    "thirty_three_lock",
                    "ring",
                    "tapo",
                    "arlo",
                    "reolink",
                    "unifi_protect",
                    "yale_connect",
                    "alertify",
                    "ical",
                    "lodgify",
                    "hostaway",
                    "guesty",
                    "acuity_scheduling",
                    "omnitec",
                    "kisi",
                    "aqara",
                    "eufy",
                    "sonos",
                    "hayward_omnilogic",
                    "jandy_iaqualink",
                    "pentair_intellicenter",
                    "hikvision_terminal",
                    "hikvision_camera",
                    "hikvision_nvr",
                    "tuya",
                    "hid_cm",
                    "google_nest",
                    "hikvision",
                    "slack",
                ]
            ]
        ] = None,
        automatically_manage_new_devices: Optional[bool] = None,
        custom_metadata: Optional[Dict[str, Union[str, bool]]] = None,
        custom_redirect_failure_url: Optional[str] = None,
        custom_redirect_url: Optional[str] = None,
        customer_key: Optional[str] = None,
        excluded_providers: Optional[List[str]] = None,
        provider_category: Optional[
            Literal[
                "stable",
                "consumer_smartlocks",
                "beta",
                "thermostats",
                "noise_sensors",
                "access_control_systems",
                "cameras",
                "pools",
                "connectors",
                "internal_beta",
            ]
        ] = None,
        wait_for_device_creation: Optional[bool] = None,
    ) -> ConnectWebview:
        """Creates a new `Connect Webview <https://www.seam.co/docs/core-concepts/connect-webviews>`_.

        To enable a user to connect their devices or systems to Seam, they must sign in to their device or system account. To enable a user to sign in, you create a ``connect_webview``. After creating the Connect Webview, you receive a URL that you can use to display the visual component of this Connect Webview for your user. You can open an iframe or new window to display the Connect Webview.

        You should make a new ``connect_webview`` for each unique login request. Each ``connect_webview`` tracks the user that signed in with it. You receive an error if you reuse a Connect Webview for the same user twice or if you use the same Connect Webview for multiple users.

        See also: `Connect Webview Process <https://www.seam.co/docs/core-concepts/connect-webviews/connect-webview-process>`_.

        :param accepted_capabilities: List of accepted device capabilities that restrict the types of devices that can be connected through the Connect Webview. If not provided, defaults will be determined based on the accepted providers.

        :param accepted_providers: Deprecated: Will be removed. Use ``provider_category`` to choose which providers the Connect Webview shows. Accepted device provider keys as an alternative to ``provider_category``. Use this parameter to specify accepted providers explicitly. To list all provider keys, use ```/devices/list_device_providers`` <https://www.seam.co/docs/api/devices/list_device_providers>`_ with no filters.

        :param automatically_manage_new_devices: Indicates whether newly-added devices should appear as `managed devices <https://www.seam.co/docs/core-concepts/devices/managed-and-unmanaged-devices>`_. See also: `Customize the Behavior Settings of Your Connect Webviews <https://www.seam.co/docs/core-concepts/connect-webviews/customizing-connect-webviews#customize-the-behavior-settings-of-your-connect-webviews>`_.

        :param custom_metadata: Custom metadata that you want to associate with the Connect Webview. Supports up to 50 JSON key:value pairs, with key names up to 40 characters long that cannot contain a period (.). `Adding custom metadata to a Connect Webview <https://www.seam.co/docs/core-concepts/connect-webviews/attaching-custom-data-to-the-connect-webview>`_ enables you to store custom information, like customer details or internal IDs from your application. The custom metadata is then transferred to any `connected accounts <https://www.seam.co/docs/core-concepts/connected-accounts>`_ that were connected using the Connect Webview, making it easy to find and filter these resources in your `workspace <https://www.seam.co/docs/core-concepts/workspaces>`_. You can also `filter Connect Webviews by custom metadata <https://www.seam.co/docs/core-concepts/connect-webviews/filtering-connect-webviews-by-custom-metadata>`_. Set a key to ``null`` or to an empty string to remove that key from the custom metadata.

        :param custom_redirect_failure_url: Alternative URL that you want to redirect the user to on an error. If you do not set this parameter, the Connect Webview falls back to the ``custom_redirect_url``.

        :param custom_redirect_url: URL that you want to redirect the user to after the provider login is complete.

        :param customer_key: Associate the Connect Webview, the connected account, and all resources under the connected account with a customer. If the connected account already exists, it will be associated with the customer. If the connected account already exists, but is already associated with a customer, the Connect Webview will show an error.

        :param excluded_providers: Deprecated: Will be removed. Use ``provider_category`` to choose which providers the Connect Webview shows. List of provider keys to exclude from the Connect Webview. These providers will not be shown when the user tries to connect an account.

        :param provider_category: Specifies the category of providers that you want to include. To list all providers within a category, use ```/devices/list_device_providers`` <https://www.seam.co/docs/api/devices/list_device_providers>`_ with the desired ``provider_category`` filter.

        :param wait_for_device_creation: Indicates whether Seam should finish syncing all devices in a newly-connected account before completing the associated Connect Webview. See also: `Customize the Behavior Settings of Your Connect Webviews <https://www.seam.co/docs/core-concepts/connect-webviews/customizing-connect-webviews#customize-the-behavior-settings-of-your-connect-webviews>`_.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    async def delete(self, *, connect_webview_id: str) -> None:
        """Deletes a `Connect Webview <https://www.seam.co/docs/core-concepts/connect-webviews>`_.

        You do not need to delete a Connect Webview once a user completes it. Instead, you can simply ignore completed Connect Webviews.

        :param connect_webview_id: ID of the Connect Webview that you want to delete."""
        raise NotImplementedError()

    @abc.abstractmethod
    async def get(self, *, connect_webview_id: str) -> ConnectWebview:
        """Returns a specified `Connect Webview <https://www.seam.co/docs/core-concepts/connect-webviews>`_.

        Unless you're using a ``custom_redirect_url``, you should poll a newly-created ``connect_webview`` to find out if the user has signed in or to get details about what devices they've connected.

        :param connect_webview_id: ID of the Connect Webview that you want to get.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    async def list(
        self,
        *,
        custom_metadata_has: Optional[Dict[str, Union[str, bool]]] = None,
        customer_key: Optional[str] = None,
        limit: Optional[float] = None,
        page_cursor: Optional[Union[str, Null]] = None,
        search: Optional[str] = None,
        user_identifier_key: Optional[str] = None,
    ) -> List[ConnectWebview]:
        """Returns a list of all `Connect Webviews <https://www.seam.co/docs/core-concepts/connect-webviews>`_.

        :param custom_metadata_has: Custom metadata pairs by which you want to `filter Connect Webviews <https://www.seam.co/docs/core-concepts/connect-webviews/filtering-connect-webviews-by-custom-metadata>`_. Returns Connect Webviews with ``custom_metadata`` that contains all of the provided key:value pairs. Key names cannot contain a period (.). Specify ``null`` to match a key that is unset. A key given an empty string is omitted from the filter.

        :param customer_key: Customer key for which you want to list connect webviews.

        :param limit: Maximum number of records to return per page.

        :param page_cursor: Identifies the specific page of results to return, obtained from the previous page's ``next_page_cursor``.

        :param search: String for which to search. Filters returned Connect Webviews to include all records that satisfy a partial match using ``connect_webview_id``, ``accepted_providers``, ``custom_metadata``, or ``customer_key``.

        :param user_identifier_key: Your user ID for the user by which you want to filter Connect Webviews.

        :returns: OK"""
        raise NotImplementedError()

    @abc.abstractmethod
    async def reconnect(
        self,
        *,
        connected_account_id: str,
        custom_redirect_failure_url: Optional[str] = None,
        custom_redirect_url: Optional[str] = None,
    ) -> ConnectWebview:
        """Creates a new `Connect Webview <https://www.seam.co/docs/core-concepts/connect-webviews>`_ that lets a user sign in again to the provider of an existing `connected account <https://www.seam.co/docs/core-concepts/connected-accounts>`_, for example after the account was disconnected.

        The Connect Webview opens directly on the connected account's provider and is associated with the connected account's customer. When the user signs in to the same provider account, Seam reconnects the existing connected account instead of creating a new one.

        :param connected_account_id: ID of the connected account that you want to reconnect.

        :param custom_redirect_failure_url: Alternative URL that you want to redirect the user to on an error. If you do not set this parameter, the Connect Webview falls back to the ``custom_redirect_url``.

        :param custom_redirect_url: URL that you want to redirect the user to after the provider login is complete.

        :returns: OK"""
        raise NotImplementedError()


class ConnectWebviews(AbstractConnectWebviews):
    def __init__(self, client: SeamHttpClient, defaults: Dict[str, Any]):
        self.client = client
        self.defaults = defaults

    @route_metadata(
        path="/connect_webviews/create",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    def create(
        self,
        *,
        accepted_capabilities: Optional[
            List[
                Literal[
                    "lock",
                    "thermostat",
                    "noise_sensor",
                    "access_control",
                    "camera",
                    "speaker",
                    "pool",
                ]
            ]
        ] = None,
        accepted_providers: Optional[
            List[
                Literal[
                    "hotek",
                    "dormakaba_community",
                    "legic_connect",
                    "akuvox",
                    "august",
                    "avigilon_alta",
                    "brivo",
                    "butterflymx",
                    "schlage",
                    "smartthings",
                    "yale",
                    "yale_access",
                    "yale_home",
                    "genie",
                    "doorking",
                    "salto",
                    "salto_ks",
                    "salto_ks_accept",
                    "lockly",
                    "ttlock",
                    "linear",
                    "noiseaware",
                    "nuki",
                    "igloo",
                    "kwikset",
                    "minut",
                    "my_2n",
                    "controlbyweb",
                    "nest",
                    "igloohome",
                    "ecobee",
                    "four_suites",
                    "dormakaba_oracode",
                    "dormakaba_oracode_iho",
                    "dormakaba_lyazon",
                    "pti",
                    "wyze",
                    "seam_passport",
                    "visionline",
                    "assa_abloy_credential_service",
                    "tedee",
                    "honeywell_resideo",
                    "honeywell_tcc",
                    "nexia",
                    "trane_home",
                    "american_standard_home",
                    "mysa",
                    "first_alert",
                    "latch",
                    "akiles",
                    "assa_abloy_vostio",
                    "assa_abloy_vostio_credential_service",
                    "tado",
                    "salto_space",
                    "sensi",
                    "sensibo",
                    "cielo",
                    "keynest",
                    "korelock",
                    "keyincode",
                    "dormakaba_ambiance",
                    "ultraloq",
                    "yacan",
                    "dusaw",
                    "sifely",
                    "thirty_three_lock",
                    "ring",
                    "tapo",
                    "arlo",
                    "reolink",
                    "unifi_protect",
                    "yale_connect",
                    "alertify",
                    "ical",
                    "lodgify",
                    "hostaway",
                    "guesty",
                    "acuity_scheduling",
                    "omnitec",
                    "kisi",
                    "aqara",
                    "eufy",
                    "sonos",
                    "hayward_omnilogic",
                    "jandy_iaqualink",
                    "pentair_intellicenter",
                    "hikvision_terminal",
                    "hikvision_camera",
                    "hikvision_nvr",
                    "tuya",
                    "hid_cm",
                    "google_nest",
                    "hikvision",
                    "slack",
                ]
            ]
        ] = None,
        automatically_manage_new_devices: Optional[bool] = None,
        custom_metadata: Optional[Dict[str, Union[str, bool]]] = None,
        custom_redirect_failure_url: Optional[str] = None,
        custom_redirect_url: Optional[str] = None,
        customer_key: Optional[str] = None,
        excluded_providers: Optional[List[str]] = None,
        provider_category: Optional[
            Literal[
                "stable",
                "consumer_smartlocks",
                "beta",
                "thermostats",
                "noise_sensors",
                "access_control_systems",
                "cameras",
                "pools",
                "connectors",
                "internal_beta",
            ]
        ] = None,
        wait_for_device_creation: Optional[bool] = None,
    ) -> ConnectWebview:
        """Creates a new `Connect Webview <https://www.seam.co/docs/core-concepts/connect-webviews>`_.

        To enable a user to connect their devices or systems to Seam, they must sign in to their device or system account. To enable a user to sign in, you create a ``connect_webview``. After creating the Connect Webview, you receive a URL that you can use to display the visual component of this Connect Webview for your user. You can open an iframe or new window to display the Connect Webview.

        You should make a new ``connect_webview`` for each unique login request. Each ``connect_webview`` tracks the user that signed in with it. You receive an error if you reuse a Connect Webview for the same user twice or if you use the same Connect Webview for multiple users.

        See also: `Connect Webview Process <https://www.seam.co/docs/core-concepts/connect-webviews/connect-webview-process>`_.

        :param accepted_capabilities: List of accepted device capabilities that restrict the types of devices that can be connected through the Connect Webview. If not provided, defaults will be determined based on the accepted providers.

        :param accepted_providers: Deprecated: Will be removed. Use ``provider_category`` to choose which providers the Connect Webview shows. Accepted device provider keys as an alternative to ``provider_category``. Use this parameter to specify accepted providers explicitly. To list all provider keys, use ```/devices/list_device_providers`` <https://www.seam.co/docs/api/devices/list_device_providers>`_ with no filters.

        :param automatically_manage_new_devices: Indicates whether newly-added devices should appear as `managed devices <https://www.seam.co/docs/core-concepts/devices/managed-and-unmanaged-devices>`_. See also: `Customize the Behavior Settings of Your Connect Webviews <https://www.seam.co/docs/core-concepts/connect-webviews/customizing-connect-webviews#customize-the-behavior-settings-of-your-connect-webviews>`_.

        :param custom_metadata: Custom metadata that you want to associate with the Connect Webview. Supports up to 50 JSON key:value pairs, with key names up to 40 characters long that cannot contain a period (.). `Adding custom metadata to a Connect Webview <https://www.seam.co/docs/core-concepts/connect-webviews/attaching-custom-data-to-the-connect-webview>`_ enables you to store custom information, like customer details or internal IDs from your application. The custom metadata is then transferred to any `connected accounts <https://www.seam.co/docs/core-concepts/connected-accounts>`_ that were connected using the Connect Webview, making it easy to find and filter these resources in your `workspace <https://www.seam.co/docs/core-concepts/workspaces>`_. You can also `filter Connect Webviews by custom metadata <https://www.seam.co/docs/core-concepts/connect-webviews/filtering-connect-webviews-by-custom-metadata>`_. Set a key to ``null`` or to an empty string to remove that key from the custom metadata.

        :param custom_redirect_failure_url: Alternative URL that you want to redirect the user to on an error. If you do not set this parameter, the Connect Webview falls back to the ``custom_redirect_url``.

        :param custom_redirect_url: URL that you want to redirect the user to after the provider login is complete.

        :param customer_key: Associate the Connect Webview, the connected account, and all resources under the connected account with a customer. If the connected account already exists, it will be associated with the customer. If the connected account already exists, but is already associated with a customer, the Connect Webview will show an error.

        :param excluded_providers: Deprecated: Will be removed. Use ``provider_category`` to choose which providers the Connect Webview shows. List of provider keys to exclude from the Connect Webview. These providers will not be shown when the user tries to connect an account.

        :param provider_category: Specifies the category of providers that you want to include. To list all providers within a category, use ```/devices/list_device_providers`` <https://www.seam.co/docs/api/devices/list_device_providers>`_ with the desired ``provider_category`` filter.

        :param wait_for_device_creation: Indicates whether Seam should finish syncing all devices in a newly-connected account before completing the associated Connect Webview. See also: `Customize the Behavior Settings of Your Connect Webviews <https://www.seam.co/docs/core-concepts/connect-webviews/customizing-connect-webviews#customize-the-behavior-settings-of-your-connect-webviews>`_.

        :returns: OK"""
        json_payload: Dict[str, Any] = {}

        if accepted_capabilities is not None:
            json_payload["accepted_capabilities"] = accepted_capabilities
        if accepted_providers is not None:
            json_payload["accepted_providers"] = accepted_providers
        if automatically_manage_new_devices is not None:
            json_payload["automatically_manage_new_devices"] = (
                automatically_manage_new_devices
            )
        if custom_metadata is not None:
            json_payload["custom_metadata"] = custom_metadata
        if custom_redirect_failure_url is not None:
            json_payload["custom_redirect_failure_url"] = custom_redirect_failure_url
        if custom_redirect_url is not None:
            json_payload["custom_redirect_url"] = custom_redirect_url
        if customer_key is not None:
            json_payload["customer_key"] = customer_key
        if excluded_providers is not None:
            json_payload["excluded_providers"] = excluded_providers
        if provider_category is not None:
            json_payload["provider_category"] = provider_category
        if wait_for_device_creation is not None:
            json_payload["wait_for_device_creation"] = wait_for_device_creation
        res = self.client.post("/connect_webviews/create", json=json_payload)

        return ConnectWebview.from_dict(
            unwrap(res, "connect_webview", "/connect_webviews/create")
        )

    @route_metadata(
        path="/connect_webviews/delete",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    def delete(self, *, connect_webview_id: str) -> None:
        """Deletes a `Connect Webview <https://www.seam.co/docs/core-concepts/connect-webviews>`_.

        You do not need to delete a Connect Webview once a user completes it. Instead, you can simply ignore completed Connect Webviews.

        :param connect_webview_id: ID of the Connect Webview that you want to delete."""
        params: Dict[str, Any] = {}

        if connect_webview_id is not None:
            params["connect_webview_id"] = connect_webview_id
        self.client.delete("/connect_webviews/delete", params=params)

        return None

    @route_metadata(
        path="/connect_webviews/get",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    def get(self, *, connect_webview_id: str) -> ConnectWebview:
        """Returns a specified `Connect Webview <https://www.seam.co/docs/core-concepts/connect-webviews>`_.

        Unless you're using a ``custom_redirect_url``, you should poll a newly-created ``connect_webview`` to find out if the user has signed in or to get details about what devices they've connected.

        :param connect_webview_id: ID of the Connect Webview that you want to get.

        :returns: OK"""
        params: Dict[str, Any] = {}

        if connect_webview_id is not None:
            params["connect_webview_id"] = connect_webview_id
        res = self.client.get("/connect_webviews/get", params=params)

        return ConnectWebview.from_dict(
            unwrap(res, "connect_webview", "/connect_webviews/get")
        )

    @route_metadata(
        path="/connect_webviews/list",
        at_least_one_parameter_names=(),
        has_pagination=True,
    )
    def list(
        self,
        *,
        custom_metadata_has: Optional[Dict[str, Union[str, bool]]] = None,
        customer_key: Optional[str] = None,
        limit: Optional[float] = None,
        page_cursor: Optional[Union[str, Null]] = None,
        search: Optional[str] = None,
        user_identifier_key: Optional[str] = None,
    ) -> List[ConnectWebview]:
        """Returns a list of all `Connect Webviews <https://www.seam.co/docs/core-concepts/connect-webviews>`_.

        :param custom_metadata_has: Custom metadata pairs by which you want to `filter Connect Webviews <https://www.seam.co/docs/core-concepts/connect-webviews/filtering-connect-webviews-by-custom-metadata>`_. Returns Connect Webviews with ``custom_metadata`` that contains all of the provided key:value pairs. Key names cannot contain a period (.). Specify ``null`` to match a key that is unset. A key given an empty string is omitted from the filter.

        :param customer_key: Customer key for which you want to list connect webviews.

        :param limit: Maximum number of records to return per page.

        :param page_cursor: Identifies the specific page of results to return, obtained from the previous page's ``next_page_cursor``.

        :param search: String for which to search. Filters returned Connect Webviews to include all records that satisfy a partial match using ``connect_webview_id``, ``accepted_providers``, ``custom_metadata``, or ``customer_key``.

        :param user_identifier_key: Your user ID for the user by which you want to filter Connect Webviews.

        :returns: OK"""
        params: Dict[str, Any] = {}

        if custom_metadata_has is not None:
            params["custom_metadata_has"] = custom_metadata_has
        if customer_key is not None:
            params["customer_key"] = customer_key
        if limit is not None:
            params["limit"] = limit
        if page_cursor is not None:
            params["page_cursor"] = page_cursor
        if search is not None:
            params["search"] = search
        if user_identifier_key is not None:
            params["user_identifier_key"] = user_identifier_key
        res = self.client.get("/connect_webviews/list", params=params)

        return PaginatedList(
            [
                ConnectWebview.from_dict(item)
                for item in unwrap_list(
                    res, "connect_webviews", "/connect_webviews/list"
                )
            ],
            pagination=res.get("pagination"),
        )

    @route_metadata(
        path="/connect_webviews/reconnect",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    def reconnect(
        self,
        *,
        connected_account_id: str,
        custom_redirect_failure_url: Optional[str] = None,
        custom_redirect_url: Optional[str] = None,
    ) -> ConnectWebview:
        """Creates a new `Connect Webview <https://www.seam.co/docs/core-concepts/connect-webviews>`_ that lets a user sign in again to the provider of an existing `connected account <https://www.seam.co/docs/core-concepts/connected-accounts>`_, for example after the account was disconnected.

        The Connect Webview opens directly on the connected account's provider and is associated with the connected account's customer. When the user signs in to the same provider account, Seam reconnects the existing connected account instead of creating a new one.

        :param connected_account_id: ID of the connected account that you want to reconnect.

        :param custom_redirect_failure_url: Alternative URL that you want to redirect the user to on an error. If you do not set this parameter, the Connect Webview falls back to the ``custom_redirect_url``.

        :param custom_redirect_url: URL that you want to redirect the user to after the provider login is complete.

        :returns: OK"""
        json_payload: Dict[str, Any] = {}

        if connected_account_id is not None:
            json_payload["connected_account_id"] = connected_account_id
        if custom_redirect_failure_url is not None:
            json_payload["custom_redirect_failure_url"] = custom_redirect_failure_url
        if custom_redirect_url is not None:
            json_payload["custom_redirect_url"] = custom_redirect_url
        res = self.client.post("/connect_webviews/reconnect", json=json_payload)

        return ConnectWebview.from_dict(
            unwrap(res, "connect_webview", "/connect_webviews/reconnect")
        )


class AsyncConnectWebviews(AbstractAsyncConnectWebviews):
    def __init__(self, client: AsyncSeamHttpClient, defaults: Dict[str, Any]):
        self.client = client
        self.defaults = defaults

    @route_metadata(
        path="/connect_webviews/create",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    async def create(
        self,
        *,
        accepted_capabilities: Optional[
            List[
                Literal[
                    "lock",
                    "thermostat",
                    "noise_sensor",
                    "access_control",
                    "camera",
                    "speaker",
                    "pool",
                ]
            ]
        ] = None,
        accepted_providers: Optional[
            List[
                Literal[
                    "hotek",
                    "dormakaba_community",
                    "legic_connect",
                    "akuvox",
                    "august",
                    "avigilon_alta",
                    "brivo",
                    "butterflymx",
                    "schlage",
                    "smartthings",
                    "yale",
                    "yale_access",
                    "yale_home",
                    "genie",
                    "doorking",
                    "salto",
                    "salto_ks",
                    "salto_ks_accept",
                    "lockly",
                    "ttlock",
                    "linear",
                    "noiseaware",
                    "nuki",
                    "igloo",
                    "kwikset",
                    "minut",
                    "my_2n",
                    "controlbyweb",
                    "nest",
                    "igloohome",
                    "ecobee",
                    "four_suites",
                    "dormakaba_oracode",
                    "dormakaba_oracode_iho",
                    "dormakaba_lyazon",
                    "pti",
                    "wyze",
                    "seam_passport",
                    "visionline",
                    "assa_abloy_credential_service",
                    "tedee",
                    "honeywell_resideo",
                    "honeywell_tcc",
                    "nexia",
                    "trane_home",
                    "american_standard_home",
                    "mysa",
                    "first_alert",
                    "latch",
                    "akiles",
                    "assa_abloy_vostio",
                    "assa_abloy_vostio_credential_service",
                    "tado",
                    "salto_space",
                    "sensi",
                    "sensibo",
                    "cielo",
                    "keynest",
                    "korelock",
                    "keyincode",
                    "dormakaba_ambiance",
                    "ultraloq",
                    "yacan",
                    "dusaw",
                    "sifely",
                    "thirty_three_lock",
                    "ring",
                    "tapo",
                    "arlo",
                    "reolink",
                    "unifi_protect",
                    "yale_connect",
                    "alertify",
                    "ical",
                    "lodgify",
                    "hostaway",
                    "guesty",
                    "acuity_scheduling",
                    "omnitec",
                    "kisi",
                    "aqara",
                    "eufy",
                    "sonos",
                    "hayward_omnilogic",
                    "jandy_iaqualink",
                    "pentair_intellicenter",
                    "hikvision_terminal",
                    "hikvision_camera",
                    "hikvision_nvr",
                    "tuya",
                    "hid_cm",
                    "google_nest",
                    "hikvision",
                    "slack",
                ]
            ]
        ] = None,
        automatically_manage_new_devices: Optional[bool] = None,
        custom_metadata: Optional[Dict[str, Union[str, bool]]] = None,
        custom_redirect_failure_url: Optional[str] = None,
        custom_redirect_url: Optional[str] = None,
        customer_key: Optional[str] = None,
        excluded_providers: Optional[List[str]] = None,
        provider_category: Optional[
            Literal[
                "stable",
                "consumer_smartlocks",
                "beta",
                "thermostats",
                "noise_sensors",
                "access_control_systems",
                "cameras",
                "pools",
                "connectors",
                "internal_beta",
            ]
        ] = None,
        wait_for_device_creation: Optional[bool] = None,
    ) -> ConnectWebview:
        """Creates a new `Connect Webview <https://www.seam.co/docs/core-concepts/connect-webviews>`_.

        To enable a user to connect their devices or systems to Seam, they must sign in to their device or system account. To enable a user to sign in, you create a ``connect_webview``. After creating the Connect Webview, you receive a URL that you can use to display the visual component of this Connect Webview for your user. You can open an iframe or new window to display the Connect Webview.

        You should make a new ``connect_webview`` for each unique login request. Each ``connect_webview`` tracks the user that signed in with it. You receive an error if you reuse a Connect Webview for the same user twice or if you use the same Connect Webview for multiple users.

        See also: `Connect Webview Process <https://www.seam.co/docs/core-concepts/connect-webviews/connect-webview-process>`_.

        :param accepted_capabilities: List of accepted device capabilities that restrict the types of devices that can be connected through the Connect Webview. If not provided, defaults will be determined based on the accepted providers.

        :param accepted_providers: Deprecated: Will be removed. Use ``provider_category`` to choose which providers the Connect Webview shows. Accepted device provider keys as an alternative to ``provider_category``. Use this parameter to specify accepted providers explicitly. To list all provider keys, use ```/devices/list_device_providers`` <https://www.seam.co/docs/api/devices/list_device_providers>`_ with no filters.

        :param automatically_manage_new_devices: Indicates whether newly-added devices should appear as `managed devices <https://www.seam.co/docs/core-concepts/devices/managed-and-unmanaged-devices>`_. See also: `Customize the Behavior Settings of Your Connect Webviews <https://www.seam.co/docs/core-concepts/connect-webviews/customizing-connect-webviews#customize-the-behavior-settings-of-your-connect-webviews>`_.

        :param custom_metadata: Custom metadata that you want to associate with the Connect Webview. Supports up to 50 JSON key:value pairs, with key names up to 40 characters long that cannot contain a period (.). `Adding custom metadata to a Connect Webview <https://www.seam.co/docs/core-concepts/connect-webviews/attaching-custom-data-to-the-connect-webview>`_ enables you to store custom information, like customer details or internal IDs from your application. The custom metadata is then transferred to any `connected accounts <https://www.seam.co/docs/core-concepts/connected-accounts>`_ that were connected using the Connect Webview, making it easy to find and filter these resources in your `workspace <https://www.seam.co/docs/core-concepts/workspaces>`_. You can also `filter Connect Webviews by custom metadata <https://www.seam.co/docs/core-concepts/connect-webviews/filtering-connect-webviews-by-custom-metadata>`_. Set a key to ``null`` or to an empty string to remove that key from the custom metadata.

        :param custom_redirect_failure_url: Alternative URL that you want to redirect the user to on an error. If you do not set this parameter, the Connect Webview falls back to the ``custom_redirect_url``.

        :param custom_redirect_url: URL that you want to redirect the user to after the provider login is complete.

        :param customer_key: Associate the Connect Webview, the connected account, and all resources under the connected account with a customer. If the connected account already exists, it will be associated with the customer. If the connected account already exists, but is already associated with a customer, the Connect Webview will show an error.

        :param excluded_providers: Deprecated: Will be removed. Use ``provider_category`` to choose which providers the Connect Webview shows. List of provider keys to exclude from the Connect Webview. These providers will not be shown when the user tries to connect an account.

        :param provider_category: Specifies the category of providers that you want to include. To list all providers within a category, use ```/devices/list_device_providers`` <https://www.seam.co/docs/api/devices/list_device_providers>`_ with the desired ``provider_category`` filter.

        :param wait_for_device_creation: Indicates whether Seam should finish syncing all devices in a newly-connected account before completing the associated Connect Webview. See also: `Customize the Behavior Settings of Your Connect Webviews <https://www.seam.co/docs/core-concepts/connect-webviews/customizing-connect-webviews#customize-the-behavior-settings-of-your-connect-webviews>`_.

        :returns: OK"""
        json_payload: Dict[str, Any] = {}

        if accepted_capabilities is not None:
            json_payload["accepted_capabilities"] = accepted_capabilities
        if accepted_providers is not None:
            json_payload["accepted_providers"] = accepted_providers
        if automatically_manage_new_devices is not None:
            json_payload["automatically_manage_new_devices"] = (
                automatically_manage_new_devices
            )
        if custom_metadata is not None:
            json_payload["custom_metadata"] = custom_metadata
        if custom_redirect_failure_url is not None:
            json_payload["custom_redirect_failure_url"] = custom_redirect_failure_url
        if custom_redirect_url is not None:
            json_payload["custom_redirect_url"] = custom_redirect_url
        if customer_key is not None:
            json_payload["customer_key"] = customer_key
        if excluded_providers is not None:
            json_payload["excluded_providers"] = excluded_providers
        if provider_category is not None:
            json_payload["provider_category"] = provider_category
        if wait_for_device_creation is not None:
            json_payload["wait_for_device_creation"] = wait_for_device_creation
        res = await self.client.post("/connect_webviews/create", json=json_payload)

        return ConnectWebview.from_dict(
            unwrap(res, "connect_webview", "/connect_webviews/create")
        )

    @route_metadata(
        path="/connect_webviews/delete",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    async def delete(self, *, connect_webview_id: str) -> None:
        """Deletes a `Connect Webview <https://www.seam.co/docs/core-concepts/connect-webviews>`_.

        You do not need to delete a Connect Webview once a user completes it. Instead, you can simply ignore completed Connect Webviews.

        :param connect_webview_id: ID of the Connect Webview that you want to delete."""
        params: Dict[str, Any] = {}

        if connect_webview_id is not None:
            params["connect_webview_id"] = connect_webview_id
        await self.client.delete("/connect_webviews/delete", params=params)

        return None

    @route_metadata(
        path="/connect_webviews/get",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    async def get(self, *, connect_webview_id: str) -> ConnectWebview:
        """Returns a specified `Connect Webview <https://www.seam.co/docs/core-concepts/connect-webviews>`_.

        Unless you're using a ``custom_redirect_url``, you should poll a newly-created ``connect_webview`` to find out if the user has signed in or to get details about what devices they've connected.

        :param connect_webview_id: ID of the Connect Webview that you want to get.

        :returns: OK"""
        params: Dict[str, Any] = {}

        if connect_webview_id is not None:
            params["connect_webview_id"] = connect_webview_id
        res = await self.client.get("/connect_webviews/get", params=params)

        return ConnectWebview.from_dict(
            unwrap(res, "connect_webview", "/connect_webviews/get")
        )

    @route_metadata(
        path="/connect_webviews/list",
        at_least_one_parameter_names=(),
        has_pagination=True,
    )
    async def list(
        self,
        *,
        custom_metadata_has: Optional[Dict[str, Union[str, bool]]] = None,
        customer_key: Optional[str] = None,
        limit: Optional[float] = None,
        page_cursor: Optional[Union[str, Null]] = None,
        search: Optional[str] = None,
        user_identifier_key: Optional[str] = None,
    ) -> List[ConnectWebview]:
        """Returns a list of all `Connect Webviews <https://www.seam.co/docs/core-concepts/connect-webviews>`_.

        :param custom_metadata_has: Custom metadata pairs by which you want to `filter Connect Webviews <https://www.seam.co/docs/core-concepts/connect-webviews/filtering-connect-webviews-by-custom-metadata>`_. Returns Connect Webviews with ``custom_metadata`` that contains all of the provided key:value pairs. Key names cannot contain a period (.). Specify ``null`` to match a key that is unset. A key given an empty string is omitted from the filter.

        :param customer_key: Customer key for which you want to list connect webviews.

        :param limit: Maximum number of records to return per page.

        :param page_cursor: Identifies the specific page of results to return, obtained from the previous page's ``next_page_cursor``.

        :param search: String for which to search. Filters returned Connect Webviews to include all records that satisfy a partial match using ``connect_webview_id``, ``accepted_providers``, ``custom_metadata``, or ``customer_key``.

        :param user_identifier_key: Your user ID for the user by which you want to filter Connect Webviews.

        :returns: OK"""
        params: Dict[str, Any] = {}

        if custom_metadata_has is not None:
            params["custom_metadata_has"] = custom_metadata_has
        if customer_key is not None:
            params["customer_key"] = customer_key
        if limit is not None:
            params["limit"] = limit
        if page_cursor is not None:
            params["page_cursor"] = page_cursor
        if search is not None:
            params["search"] = search
        if user_identifier_key is not None:
            params["user_identifier_key"] = user_identifier_key
        res = await self.client.get("/connect_webviews/list", params=params)

        return PaginatedList(
            [
                ConnectWebview.from_dict(item)
                for item in unwrap_list(
                    res, "connect_webviews", "/connect_webviews/list"
                )
            ],
            pagination=res.get("pagination"),
        )

    @route_metadata(
        path="/connect_webviews/reconnect",
        at_least_one_parameter_names=(),
        has_pagination=False,
    )
    async def reconnect(
        self,
        *,
        connected_account_id: str,
        custom_redirect_failure_url: Optional[str] = None,
        custom_redirect_url: Optional[str] = None,
    ) -> ConnectWebview:
        """Creates a new `Connect Webview <https://www.seam.co/docs/core-concepts/connect-webviews>`_ that lets a user sign in again to the provider of an existing `connected account <https://www.seam.co/docs/core-concepts/connected-accounts>`_, for example after the account was disconnected.

        The Connect Webview opens directly on the connected account's provider and is associated with the connected account's customer. When the user signs in to the same provider account, Seam reconnects the existing connected account instead of creating a new one.

        :param connected_account_id: ID of the connected account that you want to reconnect.

        :param custom_redirect_failure_url: Alternative URL that you want to redirect the user to on an error. If you do not set this parameter, the Connect Webview falls back to the ``custom_redirect_url``.

        :param custom_redirect_url: URL that you want to redirect the user to after the provider login is complete.

        :returns: OK"""
        json_payload: Dict[str, Any] = {}

        if connected_account_id is not None:
            json_payload["connected_account_id"] = connected_account_id
        if custom_redirect_failure_url is not None:
            json_payload["custom_redirect_failure_url"] = custom_redirect_failure_url
        if custom_redirect_url is not None:
            json_payload["custom_redirect_url"] = custom_redirect_url
        res = await self.client.post("/connect_webviews/reconnect", json=json_payload)

        return ConnectWebview.from_dict(
            unwrap(res, "connect_webview", "/connect_webviews/reconnect")
        )
