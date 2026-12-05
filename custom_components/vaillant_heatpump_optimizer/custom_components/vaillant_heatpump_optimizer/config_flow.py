import voluptuous as vol

from homeassistant import config_entries
from homeassistant.helpers import selector

from .const import DEFAULT_ENTITIES, DOMAIN, CONF_MIN_FLOW_SETPOINT


class VaillantHeatPumpOptimizerConfigFlow(
    config_entries.ConfigFlow, domain=DOMAIN
):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        if self._async_current_entries():
            return self.async_abort(reason="single_instance_allowed")

        if user_input is not None:
            return self.async_create_entry(
                title="Vaillant HeatPump Optimizer",
                data=user_input,
            )

        schema = {}

        for key, default in DEFAULT_ENTITIES.items():
            entity_domain = (
                "number" if key == CONF_MIN_FLOW_SETPOINT else "sensor"
            )

            schema[vol.Required(key, default=default)] = (
                selector.EntitySelector(
                    selector.EntitySelectorConfig(
                        domain=entity_domain
                    )
                )
            )

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema(schema),
        )
