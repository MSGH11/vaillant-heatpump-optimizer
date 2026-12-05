from datetime import timedelta

DOMAIN = "vaillant_heatpump_optimizer"
PLATFORMS = ["sensor"]
UPDATE_INTERVAL = timedelta(seconds=60)

CONF_FLOW_TEMPERATURE = "flow_temperature"
CONF_FLOW_SETPOINT = "flow_setpoint"
CONF_MIN_FLOW_SETPOINT = "min_flow_setpoint"
CONF_OUTDOOR_TEMPERATURE = "outdoor_temperature"
CONF_ROOM_TEMPERATURE = "room_temperature"
CONF_POWER = "power"
CONF_ENERGY_MANAGER_STATE = "energy_manager_state"
CONF_CIRCUIT_STATE = "circuit_state"
CONF_DHW_TEMPERATURE = "dhw_temperature"
CONF_DHW_SETPOINT = "dhw_setpoint"

DEFAULT_ENTITIES = {
    CONF_FLOW_TEMPERATURE: "sensor.windschoor_1_circuit_0_current_flow_temperature",
    CONF_FLOW_SETPOINT: "sensor.windschoor_1_circuit_0_flow_temperature_setpoint",
    CONF_MIN_FLOW_SETPOINT: "number.windschoor_1_circuit_0_min_flow_temperature_setpoint",
    CONF_OUTDOOR_TEMPERATURE: "sensor.windschoor_1_outdoor_temperature",
    CONF_ROOM_TEMPERATURE: "sensor.windschoor_1_zone_1_circuit_0_current_temperature",
    CONF_POWER: "sensor.windschoor_1_device_0_arotherm_plus_current_power",
    CONF_ENERGY_MANAGER_STATE: "sensor.windschoor_1_energy_manager_state",
    CONF_CIRCUIT_STATE: "sensor.windschoor_1_circuit_0_state",
    CONF_DHW_TEMPERATURE: "sensor.windschoor_1_domestic_hot_water_0_tank_temperature",
    CONF_DHW_SETPOINT: "sensor.windschoor_1_domestic_hot_water_0_setpoint",
}

ENTITY_LABELS = {
    CONF_FLOW_TEMPERATURE: "Aanvoertemperatuur",
    CONF_FLOW_SETPOINT: "Aanvoertemperatuur setpoint",
    CONF_MIN_FLOW_SETPOINT: "Minimum aanvoertemperatuur setpoint",
    CONF_OUTDOOR_TEMPERATURE: "Buitentemperatuur",
    CONF_ROOM_TEMPERATURE: "Kamertemperatuur",
    CONF_POWER: "Elektrisch vermogen",
    CONF_ENERGY_MANAGER_STATE: "Energiemanagerstatus",
    CONF_CIRCUIT_STATE: "Circuitstatus",
    CONF_DHW_TEMPERATURE: "Boilertemperatuur",
    CONF_DHW_SETPOINT: "Tapwater setpoint",
}
