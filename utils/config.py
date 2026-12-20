"""Central configuration. Values can be overridden with environment variables."""
import os

UI_BASE_URL = os.getenv("UI_BASE_URL", "https://www.saucedemo.com")
API_BASE_URL = os.getenv("API_BASE_URL", "https://restful-booker.herokuapp.com")

# Run the browser headless by default (needed in CI). Set HEADLESS=false to watch it run.
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"

DEFAULT_TIMEOUT = int(os.getenv("DEFAULT_TIMEOUT", "10"))
API_TIMEOUT = int(os.getenv("API_TIMEOUT", "30"))

# Public demo credentials published by the practice sites
STANDARD_USER = "standard_user"
LOCKED_USER = "locked_out_user"
PASSWORD = "secret_sauce"

API_ADMIN_USER = "admin"
API_ADMIN_PASSWORD = "password123"
