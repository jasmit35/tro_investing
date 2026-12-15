"""
std_app.py
---------------------------------------------------------------------------------------------------------------------
Base class that can be used for applications that will follow my "standards".
---------------------------------------------------------------------------------------------------------------------
"""

from datetime import datetime
from os import environ
from pathlib import Path
from typing import Any

from pytz import UTC

from .std_logging import StdLogging


# =============================================================================
class StdApp:
    _app_name: str = ""
    _environment: str = ""
    _logger: Any = None
    _max_return_code: int = 0
    _settings: dict
    _version: str = ""

    # -----------------------------------------------------------------------------
    # Dunder methods.
    # -----------------------------------------------------------------------------

    def __init__(self, app_name="Hello World", version="v0.0.0") -> None:
        self._app_name = app_name
        self._version = version

        #  The additional settings for an application will be loaded latter.
        #  But save the ones we have.
        self._settings = {"app_name": self._app_name, "version": self._version}

        #  The default for the environment is expected to be set in the environment variable ENVIRONMENT.
        #  Numerious parameters depend on it's value so set it and validate it before setting the other parameters.
        self._environment = environ.get("ENVIRONMENT", "undefined")
        if self._environment not in ["devl", "test", "prod"]:
            raise ValueError(f"Invalid environment - {self._environment}")

        #  Set up the default logging for the app based on the environment.
        this_day = datetime.now(tz=UTC).strftime("%y_%m_%d")
        log_file = Path.cwd() / f"logs/{self._app_name}_{this_day}.log"
        match self._environment:
            case "devl":
                self._logger = StdLogging("DEBUG", log_file)
            case "test":
                self._logger = StdLogging("DEBUG", log_file)
            case "prod":
                self._logger = StdLogging("INFO", log_file)
            case _:
                raise ValueError(f"Invalid environment - {self._environment}")

    # -----------------------------------------------------------------------------

    def __str__(self) -> str:
        return "StdApp"

    # -----------------------------------------------------------------------------

    def __repr__(self) -> str:
        return f"StdApp({self._app_name=}, {self._version=})"

    # -----------------------------------------------------------------------------
