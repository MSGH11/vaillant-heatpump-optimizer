from datetime import datetime, timezone
import logging

from homeassistant.helpers.update_coordinator import (
    DataUpdateCoordinator,
    UpdateFailed,
)

from .const import DOMAIN, UPDATE_INTERVAL

_LOGGER = logging.getLogger(__name__)

START_TARGET = 25.0
MAX_TARGET = 43.0
RAMP_STEP = 1.0
RAMP_INTERVAL_MINUTES = 10
STABLE_BAND = 0.5
STABLE_TREND = 0.10


class VaillantOptimizerCoordinator(DataUpdateCoordinator):
    """Read-only monitoring and shadow control proposal."""

    def __init__(self, hass, entry):
        super().__init__(
            hass,
            logger=_LOGGER,
            name=DOMAIN,
            update_interval=UPDATE_INTERVAL,
        )
        self.entry = entry
        self.history = []
        self.simulated_target = START_TARGET
        self.last_ramp_at = None
        self.stable_since = None
        self.was_active = False

    def _get_value(self, entity_id):
        state = self.hass.states.get(entity_id)
        if state is None or state.state in ("unknown", "unavailable"):
            return None
        try:
            return float(state.state)
        except (ValueError, TypeError):
            return state.state

    async def _async_update_data(self):
        try:
            values = {
                key: self._get_value(entity_id)
                for key, entity_id in self.entry.data.items()
            }

            now = datetime.now(timezone.utc)
            flow = values.get("flow_temperature")
            setpoint = values.get("flow_setpoint")
            circuit = str(values.get("circuit_state") or "").upper()
            manager = str(values.get("energy_manager_state") or "").upper()

            if isinstance(flow, (int, float)):
                self.history.append((now, flow))
            self.history = self.history[-30:]

            trend = None
            if len(self.history) >= 2:
                minutes = (
                    self.history[-1][0] - self.history[0][0]
                ).total_seconds() / 60
                if minutes > 0:
                    trend = round(
                        (self.history[-1][1] - self.history[0][1]) / minutes,
                        3,
                    )

            # Conservative activity gate: do not simulate ramping in standby.
            active = (
                bool(circuit)
                and circuit not in ("STANDBY", "OFF", "IDLE", "UNAVAILABLE")
                and manager not in ("STANDBY", "OFF", "IDLE", "UNAVAILABLE")
            )

            status = "Wacht op warmtevraag"
            reason = "Circuit of energiemanager staat standby; voorstel blijft ongewijzigd."

            if active and isinstance(flow, (int, float)):
                if not self.was_active:
                    self.simulated_target = START_TARGET
                    self.last_ramp_at = now
                    self.stable_since = None

                error = self.simulated_target - flow
                trend_is_stable = (
                    trend is not None and abs(trend) <= STABLE_TREND
                )

                if abs(error) <= STABLE_BAND and trend_is_stable:
                    if self.stable_since is None:
                        self.stable_since = now
                    stable_minutes = (now - self.stable_since).total_seconds() / 60
                    status = "Stabiel – voorstel vasthouden"
                    reason = (
                        f"Aanvoer ligt binnen ±{STABLE_BAND:.1f} °C van het "
                        "simulatiedoel en de trend is rustig."
                    )
                else:
                    self.stable_since = None
                    elapsed = (
                        (now - self.last_ramp_at).total_seconds() / 60
                        if self.last_ramp_at else RAMP_INTERVAL_MINUTES
                    )
                    if (
                        flow < self.simulated_target - STABLE_BAND
                        and trend is not None
                        and trend <= STABLE_TREND
                        and elapsed >= RAMP_INTERVAL_MINUTES
                    ):
                        self.simulated_target = min(
                            MAX_TARGET, self.simulated_target + RAMP_STEP
                        )
                        self.last_ramp_at = now
                        status = "Simulatie: voorstel stapsgewijs verhogen"
                        reason = (
                            "Aanvoer blijft onder het simulatiedoel en stijgt "
                            "niet voldoende; voorstel +1 °C."
                        )
                    else:
                        status = "Simulatie: doel volgen"
                        reason = (
                            "Geen verhoging: eerst de reactie van de aanvoer "
                            "afwachten."
                        )

            self.was_active = active
            values["flow_temperature_minus_setpoint"] = (
                round(flow - setpoint, 2)
                if isinstance(flow, (int, float))
                and isinstance(setpoint, (int, float))
                else None
            )
            values["flow_temperature_trend_per_minute"] = trend
            values["simulated_min_flow_target"] = round(self.simulated_target, 1)
            values["simulation_status"] = status
            values["simulation_reason"] = reason
            values["simulation_mode"] = "DRY_RUN – geen instellingen gewijzigd"
            values["monitoring_mode"] = "read_only"
            return values

        except Exception as err:
            raise UpdateFailed(str(err)) from err
