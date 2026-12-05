from datetime import datetime, timezone
import logging

from homeassistant.helpers.update_coordinator import (
    DataUpdateCoordinator,
    UpdateFailed,
)

from .const import DOMAIN, UPDATE_INTERVAL

_LOGGER = logging.getLogger(__name__)


class VaillantOptimizerCoordinator(DataUpdateCoordinator):
    def __init__(self, hass, entry):
        super().__init__(
            hass,
            logger=_LOGGER,
            name=DOMAIN,
            update_interval=UPDATE_INTERVAL,
        )
        self.entry = entry
        self.history = []

    def _get_value(self, entity_id):
        state = self.hass.states.get(entity_id)

        if state is None or state.state in ("unknown", "unavailable"):
            return None

        try:
            return float(state.state)
        except ValueError:
            return state.state

    async def _async_update_data(self):
        try:
            values = {
                key: self._get_value(entity_id)
                for key, entity_id in self.entry.data.items()
            }

            flow = values.get("flow_temperature")
            setpoint = values.get("flow_setpoint")

            if isinstance(flow, (int, float)):
                self.history.append((datetime.now(timezone.utc), flow))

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

            values["flow_temperature_minus_setpoint"] = (
                round(flow - setpoint, 2)
                if isinstance(flow, (int, float))
                and isinstance(setpoint, (int, float))
                else None
            )

            values["flow_temperature_trend_per_minute"] = trend
            values["monitoring_mode"] = "read_only"

            return values

        except Exception as err:
            raise UpdateFailed(str(err)) from err
