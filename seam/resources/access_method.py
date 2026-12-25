from typing import Any, Dict, List, Literal, Optional, Union
from dataclasses import dataclass
from ..deep_attr_dict import DeepAttrDict
from ..resource_mapping import ResourceMapping


def _from_discriminated_dict(
    d: Any, variants: Dict[str, Any], discriminator: str
) -> Any:
    variant = variants.get(d.get(discriminator))
    return DeepAttrDict(d) if variant is None else variant.from_dict(d)


@dataclass
class AccessMethod:
    """Represents an access method for an Access Grant. Access methods describe the modes of access, such as PIN codes, plastic cards, and mobile keys. For a mobile key, the access method also stores the URL for the associated Instant Key.

    :ivar access_method_id: ID of the access method.

    :ivar client_session_token: Token of the client session associated with the access method.

    :ivar code: The PIN code for code access methods. Can be null until the access method is first issued. The PIN can change after that, for example when the access method is reissued on a new device, and the ``access_method.reissued`` event carries the new PIN.

    :ivar created_at: Date and time at which the access method was created.

    :ivar customization_profile_id: ID of the customization profile associated with the access method.

    :ivar display_name: Display name of the access method.

    :ivar display_status: Human-readable sentence describing where the access method sits in its relationship with the device or access system, for example ``Ready for encoding``. For display only. The wording is not stable and is not an enumeration — it may change at any time, so never compare against or branch on it. To make decisions, read ``is_issued``, ``errors``, and ``pending_mutations``.

    :ivar errors: Errors associated with the `access method <https://www.seam.co/docs/use-cases/granting-access/creating-an-access-grant>`_.

    :ivar instant_key_url: URL of the Instant Key for mobile key access methods.

    :ivar is_assignment_required: Indicates whether an existing card credential must be assigned to this access method before it can be issued. Only applies to card-mode access methods on systems that support credential assignment.

    :ivar is_encoding_required: Indicates whether encoding with an card encoder is required to issue or reissue the plastic card associated with the access method.

    :ivar is_issued: Indicates whether the access method has been issued.

    :ivar is_ready_for_assignment: Indicates whether the access method is ready for card assignment. This is true when the access method is in card mode, has not yet been issued, and the system supports credential assignment.

    :ivar is_ready_for_encoding: Indicates whether the access method is ready to be encoded. This is true when the card has not yet been issued and the access system has received all the access the card needs. While it is false, ``pending_mutations`` contains ``waiting_for_access_on_acs_system``.

    :ivar issued_at: Date and time at which the access method was issued.

    :ivar mode: Access method mode. Supported values: ``code``, ``card``, ``mobile_key``, ``cloud_key``, ``qr_code``.

    :ivar pending_mutations: Pending mutations for the `access method <https://www.seam.co/docs/use-cases/granting-access/creating-an-access-grant>`_. Indicates operations that are in progress.

    :ivar warnings: Warnings associated with the `access method <https://www.seam.co/docs/use-cases/granting-access/creating-an-access-grant>`_.

    :ivar workspace_id: ID of the Seam workspace associated with the access method."""

    @dataclass
    class FailedToIssueError(ResourceMapping):
        """Indicates that Seam was unable to issue this `access method <https://www.seam.co/docs/use-cases/granting-access/creating-an-access-grant>`_ before its access grant started, so the recipient may be unable to access the space. This usually points to a problem that needs attention, such as an offline or disconnected device. Seam keeps retrying, and this error clears automatically if the access method is eventually issued.

        :ivar created_at: Date and time at which Seam created the error.

        :ivar error_code: Unique identifier of the type of error. Enables quick recognition and categorization of the issue.

        :ivar message: Detailed description of the error. Provides insights into the issue and potentially how to rectify it.
        """

        created_at: str
        error_code: Literal["failed_to_issue"]
        message: str

        @classmethod
        def from_dict(cls, d: Any):
            return cls(
                created_at=d.get("created_at", None),
                error_code=d.get("error_code", None),
                message=d.get("message", None),
            )

    @dataclass
    class AccessNotProvisionedError(ResourceMapping):
        """Indicates that the access system rejected the access or the credential that Seam tried to set up for this access method, so the access method cannot open the affected entrances, even after it is issued. For example, a hotel room may already be reserved or checked in for another guest, or the user may already hold as many credentials of this kind as the access system allows. The message contains the reason that the access system gave. Seam keeps retrying, and this error clears automatically once the access system accepts the access or the credential.

        :ivar created_at: Date and time at which Seam created the error.

        :ivar error_code: Unique identifier of the type of error. Enables quick recognition and categorization of the issue.

        :ivar message: Detailed description of the error. Provides insights into the issue and potentially how to rectify it.
        """

        created_at: str
        error_code: Literal["access_not_provisioned"]
        message: str

        @classmethod
        def from_dict(cls, d: Any):
            return cls(
                created_at=d.get("created_at", None),
                error_code=d.get("error_code", None),
                message=d.get("message", None),
            )

    @dataclass
    class FailedToDeleteError(ResourceMapping):
        """Indicates that Seam has not removed this `access method <https://www.seam.co/docs/use-cases/granting-access/creating-an-access-grant>`_ from every device and access system in time after its access grant ended or the access method was deleted, so the recipient may still have access. This usually points to an offline or disconnected device. Seam keeps trying to remove it, and this error clears automatically once the access method is removed.

        :ivar created_at: Date and time at which Seam created the error.

        :ivar error_code: Unique identifier of the type of error. Enables quick recognition and categorization of the issue.

        :ivar message: Detailed description of the error. Provides insights into the issue and potentially how to rectify it.
        """

        created_at: str
        error_code: Literal["failed_to_delete"]
        message: str

        @classmethod
        def from_dict(cls, d: Any):
            return cls(
                created_at=d.get("created_at", None),
                error_code=d.get("error_code", None),
                message=d.get("message", None),
            )

    @dataclass
    class ProvisioningAccessPendingMutation(ResourceMapping):
        """Seam is in the process of provisioning access for this access method on new devices.

        :ivar created_at: Date and time at which the mutation was created.

        :ivar from_: Previous device configuration.

        :ivar message: Detailed description of the mutation.

        :ivar mutation_code: Mutation code to indicate that Seam is in the process of provisioning access for this access method on new devices.

        :ivar to: New device configuration."""

        @dataclass
        class From(ResourceMapping):
            """Previous device configuration.

            :ivar device_ids: Previous device IDs where access was provisioned."""

            device_ids: List[str]

            @classmethod
            def from_dict(cls, d: Any):
                return cls(
                    device_ids=d.get("device_ids", None),
                )

        @dataclass
        class To(ResourceMapping):
            """New device configuration.

            :ivar device_ids: New device IDs where access is being provisioned."""

            device_ids: List[str]

            @classmethod
            def from_dict(cls, d: Any):
                return cls(
                    device_ids=d.get("device_ids", None),
                )

        created_at: str
        from_: Optional[From]
        message: str
        mutation_code: Literal["provisioning_access"]
        to: Optional[To]

        @classmethod
        def from_dict(cls, d: Any):
            return cls(
                created_at=d.get("created_at", None),
                from_=(
                    cls.From.from_dict(d.get("from"))
                    if d.get("from") is not None
                    else None
                ),
                message=d.get("message", None),
                mutation_code=d.get("mutation_code", None),
                to=cls.To.from_dict(d.get("to")) if d.get("to") is not None else None,
            )

    @dataclass
    class RevokingAccessPendingMutation(ResourceMapping):
        """Seam is in the process of revoking access for this access method from devices.

        :ivar created_at: Date and time at which the mutation was created.

        :ivar from_: Previous device configuration.

        :ivar message: Detailed description of the mutation.

        :ivar mutation_code: Mutation code to indicate that Seam is in the process of revoking access for this access method from devices.

        :ivar to: New device configuration."""

        @dataclass
        class From(ResourceMapping):
            """Previous device configuration.

            :ivar device_ids: Previous device IDs where access existed."""

            device_ids: List[str]

            @classmethod
            def from_dict(cls, d: Any):
                return cls(
                    device_ids=d.get("device_ids", None),
                )

        @dataclass
        class To(ResourceMapping):
            """New device configuration.

            :ivar device_ids: New device IDs where access should remain."""

            device_ids: List[str]

            @classmethod
            def from_dict(cls, d: Any):
                return cls(
                    device_ids=d.get("device_ids", None),
                )

        created_at: str
        from_: Optional[From]
        message: str
        mutation_code: Literal["revoking_access"]
        to: Optional[To]

        @classmethod
        def from_dict(cls, d: Any):
            return cls(
                created_at=d.get("created_at", None),
                from_=(
                    cls.From.from_dict(d.get("from"))
                    if d.get("from") is not None
                    else None
                ),
                message=d.get("message", None),
                mutation_code=d.get("mutation_code", None),
                to=cls.To.from_dict(d.get("to")) if d.get("to") is not None else None,
            )

    @dataclass
    class UpdatingAccessTimesPendingMutation(ResourceMapping):
        """Seam is in the process of updating the access times for this access method.

        :ivar created_at: Date and time at which the mutation was created.

        :ivar from_: Previous access time configuration.

        :ivar message: Detailed description of the mutation.

        :ivar mutation_code: Mutation code to indicate that Seam is in the process of updating the access times for this access method.

        :ivar to: New access time configuration."""

        @dataclass
        class From(ResourceMapping):
            """Previous access time configuration.

            :ivar ends_at: Previous end time for access.

            :ivar starts_at: Previous start time for access."""

            ends_at: Optional[str]
            starts_at: Optional[str]

            @classmethod
            def from_dict(cls, d: Any):
                return cls(
                    ends_at=d.get("ends_at", None),
                    starts_at=d.get("starts_at", None),
                )

        @dataclass
        class To(ResourceMapping):
            """New access time configuration.

            :ivar ends_at: New end time for access.

            :ivar starts_at: New start time for access."""

            ends_at: Optional[str]
            starts_at: Optional[str]

            @classmethod
            def from_dict(cls, d: Any):
                return cls(
                    ends_at=d.get("ends_at", None),
                    starts_at=d.get("starts_at", None),
                )

        created_at: str
        from_: Optional[From]
        message: str
        mutation_code: Literal["updating_access_times"]
        to: Optional[To]

        @classmethod
        def from_dict(cls, d: Any):
            return cls(
                created_at=d.get("created_at", None),
                from_=(
                    cls.From.from_dict(d.get("from"))
                    if d.get("from") is not None
                    else None
                ),
                message=d.get("message", None),
                mutation_code=d.get("mutation_code", None),
                to=cls.To.from_dict(d.get("to")) if d.get("to") is not None else None,
            )

    @dataclass
    class WaitingForAccessOnAcsSystemPendingMutation(ResourceMapping):
        """The access system has not yet received all the access this card needs. A card encoded now would carry only the access the system already has, so wait until this clears before encoding.

        :ivar created_at: Date and time at which the mutation was created.

        :ivar message: Detailed description of the mutation.

        :ivar mutation_code: Mutation code to indicate that the access system has not yet received all the access this card needs, so the card is not ready to be encoded.
        """

        created_at: str
        message: str
        mutation_code: Literal["waiting_for_access_on_acs_system"]

        @classmethod
        def from_dict(cls, d: Any):
            return cls(
                created_at=d.get("created_at", None),
                message=d.get("message", None),
                mutation_code=d.get("mutation_code", None),
            )

    @dataclass
    class BeingDeletedWarning(ResourceMapping):
        """Indicates that the `access method <https://www.seam.co/docs/use-cases/granting-access/creating-an-access-grant>`_ is being deleted.

        :ivar created_at: Date and time at which Seam created the warning.

        :ivar message: Detailed description of the warning. Provides insights into the issue and potentially how to rectify it.

        :ivar warning_code: Unique identifier of the type of warning. Enables quick recognition and categorization of the issue.
        """

        created_at: str
        message: str
        warning_code: Literal["being_deleted"]

        @classmethod
        def from_dict(cls, d: Any):
            return cls(
                created_at=d.get("created_at", None),
                message=d.get("message", None),
                warning_code=d.get("warning_code", None),
            )

    @dataclass
    class UpdatingAccessTimesWarning(ResourceMapping):
        """Indicates that the access times for this `access method <https://www.seam.co/docs/use-cases/granting-access/creating-an-access-grant>`_ are being updated.

        :ivar created_at: Date and time at which Seam created the warning.

        :ivar message: Detailed description of the warning. Provides insights into the issue and potentially how to rectify it.

        :ivar warning_code: Unique identifier of the type of warning. Enables quick recognition and categorization of the issue.
        """

        created_at: str
        message: str
        warning_code: Literal["updating_access_times"]

        @classmethod
        def from_dict(cls, d: Any):
            return cls(
                created_at=d.get("created_at", None),
                message=d.get("message", None),
                warning_code=d.get("warning_code", None),
            )

    @dataclass
    class PulledBackupAccessCodeWarning(ResourceMapping):
        """Indicates that all attempts to create an access code on this device before the start time failed and a backup access code was used to ensure access was provided in time.

        :ivar created_at: Date and time at which Seam created the warning.

        :ivar message: Detailed description of the warning. Provides insights into the issue and potentially how to rectify it.

        :ivar original_access_method_id: ID of the original access method from which this backup access method was split, if applicable.

        :ivar warning_code: Unique identifier of the type of warning. Enables quick recognition and categorization of the issue.
        """

        created_at: str
        message: str
        original_access_method_id: Optional[str]
        warning_code: Literal["pulled_backup_access_code"]

        @classmethod
        def from_dict(cls, d: Any):
            return cls(
                created_at=d.get("created_at", None),
                message=d.get("message", None),
                original_access_method_id=d.get("original_access_method_id", None),
                warning_code=d.get("warning_code", None),
            )

    @dataclass
    class DelayInIssuingWarning(ResourceMapping):
        """Indicates that Seam has not yet issued this `access method <https://www.seam.co/docs/use-cases/granting-access/creating-an-access-grant>`_, even though its access grant is about to begin, so access may not be ready when the recipient arrives. Seam is still attempting to issue it, and this warning clears automatically once issuance succeeds.

        :ivar created_at: Date and time at which Seam created the warning.

        :ivar message: Detailed description of the warning. Provides insights into the issue and potentially how to rectify it.

        :ivar warning_code: Unique identifier of the type of warning. Enables quick recognition and categorization of the issue.
        """

        created_at: str
        message: str
        warning_code: Literal["delay_in_issuing"]

        @classmethod
        def from_dict(cls, d: Any):
            return cls(
                created_at=d.get("created_at", None),
                message=d.get("message", None),
                warning_code=d.get("warning_code", None),
            )

    @dataclass
    class UserIdentityMissingEmailAddressWarning(ResourceMapping):
        """Indicates that the access system delivers this mobile key through an app invitation sent to the recipient's email address, but the `user identity <https://www.seam.co/docs/capability-guides/mobile-access/managing-mobile-app-user-accounts-with-user-identities>`_ for this `access grant <https://www.seam.co/docs/use-cases/granting-access/creating-an-access-grant>`_ has no email address, so the mobile key cannot be delivered. Set an email address on the user identity when you create the access grant.

        :ivar created_at: Date and time at which Seam created the warning.

        :ivar message: Detailed description of the warning. Provides insights into the issue and potentially how to rectify it.

        :ivar warning_code: Unique identifier of the type of warning. Enables quick recognition and categorization of the issue.
        """

        created_at: str
        message: str
        warning_code: Literal["user_identity_missing_email_address"]

        @classmethod
        def from_dict(cls, d: Any):
            return cls(
                created_at=d.get("created_at", None),
                message=d.get("message", None),
                warning_code=d.get("warning_code", None),
            )

    @dataclass
    class UserIdentityMissingPhoneNumberWarning(ResourceMapping):
        """Indicates that the access system delivers this mobile key to the recipient's phone number, but the `user identity <https://www.seam.co/docs/capability-guides/mobile-access/managing-mobile-app-user-accounts-with-user-identities>`_ for this `access grant <https://www.seam.co/docs/use-cases/granting-access/creating-an-access-grant>`_ has no phone number, so the mobile key cannot be delivered. Set a phone number on the user identity when you create the access grant.

        :ivar created_at: Date and time at which Seam created the warning.

        :ivar message: Detailed description of the warning. Provides insights into the issue and potentially how to rectify it.

        :ivar warning_code: Unique identifier of the type of warning. Enables quick recognition and categorization of the issue.
        """

        created_at: str
        message: str
        warning_code: Literal["user_identity_missing_phone_number"]

        @classmethod
        def from_dict(cls, d: Any):
            return cls(
                created_at=d.get("created_at", None),
                message=d.get("message", None),
                warning_code=d.get("warning_code", None),
            )

    @dataclass
    class RequestedCodeUnavailableWarning(ResourceMapping):
        """Indicates that the access system could not use the PIN code requested for this `access method <https://www.seam.co/docs/use-cases/granting-access/creating-an-access-grant>`_, for example because it did not meet the access system's PIN rules, so the access system assigned a different code. Give the recipient the assigned code.

        :ivar created_at: Date and time at which Seam created the warning.

        :ivar message: Detailed description of the warning. Provides insights into the issue and potentially how to rectify it.

        :ivar new_code: The PIN code that was assigned instead.

        :ivar original_code: The originally requested PIN code that could not be used.

        :ivar warning_code: Unique identifier of the type of warning. Enables quick recognition and categorization of the issue.
        """

        created_at: str
        message: str
        new_code: str
        original_code: str
        warning_code: Literal["requested_code_unavailable"]

        @classmethod
        def from_dict(cls, d: Any):
            return cls(
                created_at=d.get("created_at", None),
                message=d.get("message", None),
                new_code=d.get("new_code", None),
                original_code=d.get("original_code", None),
                warning_code=d.get("warning_code", None),
            )

    @dataclass
    class ScheduleRoundedUpWarning(ResourceMapping):
        """Indicates that the access system can only end card access on fixed time marks, so access was extended past ``ends_at`` to the next mark. The message states when access actually ends.

        :ivar created_at: Date and time at which Seam created the warning.

        :ivar message: Detailed description of the warning. Provides insights into the issue and potentially how to rectify it.

        :ivar warning_code: Unique identifier of the type of warning. Enables quick recognition and categorization of the issue.
        """

        created_at: str
        message: str
        warning_code: Literal["schedule_rounded_up"]

        @classmethod
        def from_dict(cls, d: Any):
            return cls(
                created_at=d.get("created_at", None),
                message=d.get("message", None),
                warning_code=d.get("warning_code", None),
            )

    Errors = Union[FailedToIssueError, AccessNotProvisionedError, FailedToDeleteError]
    _ErrorsVariants = {
        "failed_to_issue": FailedToIssueError,
        "access_not_provisioned": AccessNotProvisionedError,
        "failed_to_delete": FailedToDeleteError,
    }

    PendingMutations = Union[
        ProvisioningAccessPendingMutation,
        RevokingAccessPendingMutation,
        UpdatingAccessTimesPendingMutation,
        WaitingForAccessOnAcsSystemPendingMutation,
    ]
    _PendingMutationsVariants = {
        "provisioning_access": ProvisioningAccessPendingMutation,
        "revoking_access": RevokingAccessPendingMutation,
        "updating_access_times": UpdatingAccessTimesPendingMutation,
        "waiting_for_access_on_acs_system": WaitingForAccessOnAcsSystemPendingMutation,
    }

    Warnings = Union[
        BeingDeletedWarning,
        UpdatingAccessTimesWarning,
        PulledBackupAccessCodeWarning,
        DelayInIssuingWarning,
        UserIdentityMissingEmailAddressWarning,
        UserIdentityMissingPhoneNumberWarning,
        RequestedCodeUnavailableWarning,
        ScheduleRoundedUpWarning,
    ]
    _WarningsVariants = {
        "being_deleted": BeingDeletedWarning,
        "updating_access_times": UpdatingAccessTimesWarning,
        "pulled_backup_access_code": PulledBackupAccessCodeWarning,
        "delay_in_issuing": DelayInIssuingWarning,
        "user_identity_missing_email_address": UserIdentityMissingEmailAddressWarning,
        "user_identity_missing_phone_number": UserIdentityMissingPhoneNumberWarning,
        "requested_code_unavailable": RequestedCodeUnavailableWarning,
        "schedule_rounded_up": ScheduleRoundedUpWarning,
    }

    access_method_id: str
    client_session_token: Optional[str]
    code: Optional[str]
    created_at: str
    customization_profile_id: Optional[str]
    display_name: str
    display_status: str
    errors: List[Errors]
    instant_key_url: Optional[str]
    is_assignment_required: Optional[bool]
    is_encoding_required: Optional[bool]
    is_issued: bool
    is_ready_for_assignment: Optional[bool]
    is_ready_for_encoding: Optional[bool]
    issued_at: Optional[str]
    mode: Literal["code", "card", "mobile_key", "cloud_key", "qr_code"]
    pending_mutations: List[PendingMutations]
    warnings: List[Warnings]
    workspace_id: str

    @classmethod
    def from_dict(cls, d: Any):
        return cls(
            access_method_id=d.get("access_method_id", None),
            client_session_token=d.get("client_session_token", None),
            code=d.get("code", None),
            created_at=d.get("created_at", None),
            customization_profile_id=d.get("customization_profile_id", None),
            display_name=d.get("display_name", None),
            display_status=d.get("display_status", None),
            errors=[
                _from_discriminated_dict(i, cls._ErrorsVariants, "error_code")
                for i in d.get("errors") or []
            ],
            instant_key_url=d.get("instant_key_url", None),
            is_assignment_required=d.get("is_assignment_required", None),
            is_encoding_required=d.get("is_encoding_required", None),
            is_issued=d.get("is_issued", None),
            is_ready_for_assignment=d.get("is_ready_for_assignment", None),
            is_ready_for_encoding=d.get("is_ready_for_encoding", None),
            issued_at=d.get("issued_at", None),
            mode=d.get("mode", None),
            pending_mutations=[
                _from_discriminated_dict(
                    i, cls._PendingMutationsVariants, "mutation_code"
                )
                for i in d.get("pending_mutations") or []
            ],
            warnings=[
                _from_discriminated_dict(i, cls._WarningsVariants, "warning_code")
                for i in d.get("warnings") or []
            ],
            workspace_id=d.get("workspace_id", None),
        )
