"""Config flow for Techem DE integration."""

from __future__ import annotations

import logging
from collections.abc import Mapping
from typing import Any

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.config_entries import ConfigEntry, ConfigFlowResult
from homeassistant.const import CONF_EMAIL, CONF_PASSWORD

from .const import (
    CONF_PROPERTY_ID,
    CONF_SCAN_INTERVAL,
    DEFAULT_SCAN_INTERVAL,
    DOMAIN,
)
from .techem_api import TechemApiClient, TechemAuthError, TechemInvalidCredentialsError

_LOGGER = logging.getLogger(__name__)

STEP_USER_DATA_SCHEMA = vol.Schema(
    {
        vol.Required(CONF_EMAIL): str,
        vol.Required(CONF_PASSWORD): str,
        vol.Optional(CONF_PROPERTY_ID, default=""): str,
        vol.Optional(CONF_SCAN_INTERVAL, default=DEFAULT_SCAN_INTERVAL): vol.All(
            int, vol.Range(min=60, max=1440)
        ),
    }
)

STEP_CREDENTIALS_SCHEMA = vol.Schema(
    {
        vol.Required(CONF_EMAIL): str,
        vol.Required(CONF_PASSWORD): str,
    }
)


async def _async_validate_login(
    email: str, password: str, property_id: str
) -> tuple[dict[str, str], str]:
    """Log in once and return form errors and the (detected) property ID."""
    client = TechemApiClient(email, password, property_id)
    try:
        await client.authenticate()
    except TechemInvalidCredentialsError as err:
        _LOGGER.warning("Techem rejected the credentials: %s", err)
        return {"base": "invalid_auth"}, property_id
    except TechemAuthError as err:
        _LOGGER.error("Techem login failed: %s", err)
        return {"base": "cannot_connect"}, property_id
    except Exception:
        _LOGGER.exception("Unexpected error during authentication")
        return {"base": "cannot_connect"}, property_id
    return {}, client.property_id


class TechemDEConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Techem DE."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Handle the initial step."""
        errors: dict[str, str] = {}

        if user_input is not None:
            email = user_input[CONF_EMAIL]
            password = user_input[CONF_PASSWORD]

            # If property_id was empty, it is auto-detected from the token
            errors, property_id = await _async_validate_login(
                email, password, user_input.get(CONF_PROPERTY_ID, "")
            )

            if not errors and not property_id:
                errors["base"] = "no_property_id"

            if not errors:
                # Ensure unique entry per email
                await self.async_set_unique_id(email.lower())
                self._abort_if_unique_id_configured()

                return self.async_create_entry(
                    title=f"Techem ({email})",
                    data={
                        CONF_EMAIL: email,
                        CONF_PASSWORD: password,
                        CONF_PROPERTY_ID: property_id,
                        CONF_SCAN_INTERVAL: user_input.get(
                            CONF_SCAN_INTERVAL, DEFAULT_SCAN_INTERVAL
                        ),
                    },
                )

        return self.async_show_form(
            step_id="user",
            data_schema=STEP_USER_DATA_SCHEMA,
            errors=errors,
        )

    async def async_step_reauth(
        self, entry_data: Mapping[str, Any]
    ) -> ConfigFlowResult:
        """Start when Techem rejects the stored credentials."""
        return await self.async_step_reauth_confirm()

    async def async_step_reauth_confirm(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Ask for new credentials after they were rejected."""
        return await self._async_step_credentials(
            "reauth_confirm", self._get_reauth_entry(), user_input
        )

    async def async_step_reconfigure(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Change the credentials manually."""
        return await self._async_step_credentials(
            "reconfigure", self._get_reconfigure_entry(), user_input
        )

    async def _async_step_credentials(
        self,
        step_id: str,
        entry: ConfigEntry,
        user_input: dict[str, Any] | None,
    ) -> ConfigFlowResult:
        """Validate new credentials and store them in the existing entry."""
        errors: dict[str, str] = {}

        if user_input is not None:
            email = user_input[CONF_EMAIL]
            password = user_input[CONF_PASSWORD]
            # The apartment stays the same, only the login changes
            errors, _ = await _async_validate_login(
                email, password, entry.data.get(CONF_PROPERTY_ID, "")
            )

            if not errors:
                unique_id = email.lower()
                if any(
                    other.unique_id == unique_id
                    for other in self._async_current_entries(include_ignore=False)
                    if other.entry_id != entry.entry_id
                ):
                    return self.async_abort(reason="already_configured")

                return self.async_update_reload_and_abort(
                    entry,
                    unique_id=unique_id,
                    title=f"Techem ({email})",
                    data_updates={CONF_EMAIL: email, CONF_PASSWORD: password},
                )

        return self.async_show_form(
            step_id=step_id,
            data_schema=self.add_suggested_values_to_schema(
                STEP_CREDENTIALS_SCHEMA, {CONF_EMAIL: entry.data[CONF_EMAIL]}
            ),
            description_placeholders={"email": entry.data[CONF_EMAIL]},
            errors=errors,
        )
