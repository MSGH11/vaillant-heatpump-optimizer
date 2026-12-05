from homeassistant.components.sensor import SensorEntity
from homeassistant.const import UnitOfTemperature
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import (
    CONF_CIRCUIT_STATE,
    CONF_DHW_SETPOINT,
    CONF_DHW_TEMPERATURE,
    CONF_ENERGY_MANAGER_STATE,
    CONF_FLOW_SETPOINT,
    CONF_FLOW_TEMPERATURE,
    CONF_MIN_FLOW_SETPOINT,
    CONF_OUTDOOR_TEMPERATURE,
    CONF_POWER,
    CONF_ROOM_TEMPERATURE,
    DOMAIN,
    ENTITY_LABELS,
)


async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id]
    entities = [
        VaillantSourceSensor(coordinator, entry, key, label)
        for key, label in ENTITY_LABELS.items()
    ]
    entities.extend([
        VaillantCalculatedSensor(
            coordinator, "flow_temperature_minus_setpoint",
            "Verschil aanvoertemperatuur", "°C"
        ),
        VaillantCalculatedSensor(
            coordinator, "flow_temperature_trend_per_minute",
            "Aanvoertemperatuurtrend", "°C/min"
        ),
        VaillantCalculatedSensor(
            coordinator, "simulated_min_flow_target",
            "Simulatie doel minimum aanvoertemperatuur", "°C"
        ),
        VaillantCalculatedSensor(
            coordinator, "simulation_status",
            "Optimizer simulatiestatus", None
        ),
        VaillantCalculatedSensor(
            coordinator, "simulation_reason",
            "Optimizer toelichting", None
        ),
    ])
    async_add_entities(entities)


class VaillantSourceSensor(CoordinatorEntity, SensorEntity):
    def __init__(self, coordinator, entry, key, label):
        super().__init__(coordinator)
        self.key = key
        self._attr_name = label
        self._attr_unique_id = f"{entry.entry_id}_{key}"
        if key in (
            CONF_FLOW_TEMPERATURE,
            CONF_FLOW_SETPOINT,
            CONF_MIN_FLOW_SETPOINT,
            CONF_OUTDOOR_TEMPERATURE,
            CONF_ROOM_TEMPERATURE,
            CONF_DHW_TEMPERATURE,
            CONF_DHW_SETPOINT,
        ):
            self._attr_native_unit_of_measurement = UnitOfTemperature.CELSIUS

    @property
    def native_value(self):
        return self.coordinator.data.get(self.key)

    @property
    def extra_state_attributes(self):
        return {
            "source_entity": self.coordinator.entry.data.get(self.key),
            "mode": "read_only",
        }


class VaillantCalculatedSensor(CoordinatorEntity, SensorEntity):
    def __init__(self, coordinator, key, name, unit):
        super().__init__(coordinator)
        self.key = key
        self._attr_name = name
        self._attr_unique_id = f"{coordinator.entry.entry_id}_{key}"
        if unit:
            self._attr_native_unit_of_measurement = unit

    @property
    def native_value(self):
        return self.coordinator.data.get(self.key)

    @property
    def extra_state_attributes(self):
        return {
            "mode": "DRY_RUN",
            "description": "Simulatie; schrijft geen instellingen naar Vaillant.",
        }
