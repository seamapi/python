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
class PoolSchedule:
    """Represents a pool schedule, which heats pool or spa water to a set point between a start and an end time. When schedules on the same water overlap, Seam heats to the highest set point among them. Pool heating needs circulating water, and Seam never starts pumps or moves valves.

    :ivar created_at: Date and time at which the pool schedule was created.

    :ivar device_id: ID of the device for the pool or spa water that the schedule heats.

    :ivar ends_at: Date and time at which Seam stops heating for this schedule, in `ISO 8601 <https://www.iso.org/iso-8601-date-and-time-format.html>`_ format. Unless another schedule is active, Seam turns the heating off.

    :ivar errors: Errors associated with the pool schedule.

    :ivar name: User-friendly name to identify the pool schedule.

    :ivar pool_schedule_id: ID of the pool schedule.

    :ivar pool_schedule_key: Your key for the pool schedule, for example the ID of the reservation it heats the pool for. Pool schedules that reservation automations create use the reservation key.

    :ivar starts_at: Date and time at which Seam starts heating the pool or spa, in `ISO 8601 <https://www.iso.org/iso-8601-date-and-time-format.html>`_ format. Heating can take hours, so set this early enough for the water to reach the set point.

    :ivar temperature_setting: Temperature setting that Seam applies during the schedule.

    :ivar warnings: Warnings associated with the pool schedule.

    :ivar workspace_id: ID of the workspace that contains the pool schedule."""

    @dataclass
    class HeatingSetPointOutOfRangeError(ResourceMapping):
        """Indicates that the pool schedule's set point is outside the range the pool or spa now accepts, so Seam will not heat to it. Update the schedule to a set point within the device's ``properties.min_heating_set_point_*`` and ``properties.max_heating_set_point_*`` range. If a reservation automation created the schedule, change the set point in the automation instead.

        :ivar created_at: Date and time at which Seam created the issue.

        :ivar error_code: Unique identifier of the type of error. Enables quick recognition and categorization of the issue.

        :ivar message: Detailed description of the issue. Provides insights into the issue and potentially how to rectify it.
        """

        created_at: str
        error_code: Literal["heating_set_point_out_of_range"]
        message: str

        @classmethod
        def from_dict(cls, d: Any):
            return cls(
                created_at=d.get("created_at", None),
                error_code=d.get("error_code", None),
                message=d.get("message", None),
            )

    @dataclass
    class TemperatureSetting(ResourceMapping):
        """Temperature setting that Seam applies during the schedule.

        :ivar heating_set_point_celsius: Temperature to which Seam heats the water during the schedule, in °C.

        :ivar heating_set_point_fahrenheit: Temperature to which Seam heats the water during the schedule, in °F.
        """

        heating_set_point_celsius: float
        heating_set_point_fahrenheit: float

        @classmethod
        def from_dict(cls, d: Any):
            return cls(
                heating_set_point_celsius=d.get("heating_set_point_celsius", None),
                heating_set_point_fahrenheit=d.get(
                    "heating_set_point_fahrenheit", None
                ),
            )

    @dataclass
    class WaterNotCirculatingWarning(ResourceMapping):
        """Indicates that the pool schedule is active but the pool or spa water is not circulating, so the heater cannot heat it. Pool schedules do not start circulation; the water heats once the pool's own pump schedule or someone at the pool starts the pump.

        :ivar created_at: Date and time at which Seam created the issue.

        :ivar message: Detailed description of the issue. Provides insights into the issue and potentially how to rectify it.

        :ivar warning_code: Unique identifier of the type of warning. Enables quick recognition and categorization of the issue.
        """

        created_at: str
        message: str
        warning_code: Literal["water_not_circulating"]

        @classmethod
        def from_dict(cls, d: Any):
            return cls(
                created_at=d.get("created_at", None),
                message=d.get("message", None),
                warning_code=d.get("warning_code", None),
            )

    @dataclass
    class ScheduleActivationMayFailWarning(ResourceMapping):
        """Indicates that Seam may be unable to change the pool or spa heating when the pool schedule starts or ends. The warning message explains the cause, for example the pool controller being offline or in service mode. Present while the schedule is active or starts within an hour; Seam keeps retrying and the warning clears once the cause does.

        :ivar created_at: Date and time at which Seam created the issue.

        :ivar message: Detailed description of the issue. Provides insights into the issue and potentially how to rectify it.

        :ivar warning_code: Unique identifier of the type of warning. Enables quick recognition and categorization of the issue.
        """

        created_at: str
        message: str
        warning_code: Literal["schedule_activation_may_fail"]

        @classmethod
        def from_dict(cls, d: Any):
            return cls(
                created_at=d.get("created_at", None),
                message=d.get("message", None),
                warning_code=d.get("warning_code", None),
            )

    Errors = Union[HeatingSetPointOutOfRangeError]
    _ErrorsVariants = {
        "heating_set_point_out_of_range": HeatingSetPointOutOfRangeError,
    }

    Warnings = Union[WaterNotCirculatingWarning, ScheduleActivationMayFailWarning]
    _WarningsVariants = {
        "water_not_circulating": WaterNotCirculatingWarning,
        "schedule_activation_may_fail": ScheduleActivationMayFailWarning,
    }

    created_at: str
    device_id: str
    ends_at: str
    errors: List[Errors]
    name: Optional[str]
    pool_schedule_id: str
    pool_schedule_key: Optional[str]
    starts_at: str
    temperature_setting: Optional[TemperatureSetting]
    warnings: List[Warnings]
    workspace_id: str

    @classmethod
    def from_dict(cls, d: Any):
        return cls(
            created_at=d.get("created_at", None),
            device_id=d.get("device_id", None),
            ends_at=d.get("ends_at", None),
            errors=[
                _from_discriminated_dict(i, cls._ErrorsVariants, "error_code")
                for i in d.get("errors") or []
            ],
            name=d.get("name", None),
            pool_schedule_id=d.get("pool_schedule_id", None),
            pool_schedule_key=d.get("pool_schedule_key", None),
            starts_at=d.get("starts_at", None),
            temperature_setting=(
                cls.TemperatureSetting.from_dict(d.get("temperature_setting"))
                if d.get("temperature_setting") is not None
                else None
            ),
            warnings=[
                _from_discriminated_dict(i, cls._WarningsVariants, "warning_code")
                for i in d.get("warnings") or []
            ],
            workspace_id=d.get("workspace_id", None),
        )
