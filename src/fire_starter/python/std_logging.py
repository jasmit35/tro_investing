"""
std_logging.py

This module provides a simple logging utility for Python applications.
It uses the built-in logging module to log messages to a file.
The logging level is set to DEBUG by default, and the log messages
are formatted with a timestamp, log level, and message.

The StdLogging class provides methods for logging messages at
different levels: debug, info, warning, error, exception, and critical.

The function_logger decorator can be used to log the start and end
of a function, along with its arguments and return value.
"""

from logging import basicConfig, getLogger, shutdown


class StdLogging:
    _std_logger = None

    # ----------------------------------------------------------------------------------------------------
    def __init__(self, log_level, log_name):
        basicConfig(
            level=log_level,
            filename=f"{log_name}",
            datefmt="%Y-%m-%d %H:%M:%S",
            format="%(asctime)s - %(levelname)8s - %(message)s",
        )
        self._std_logger = getLogger("fire_starter")

    # -------------------------------------------------------------------------------------------------------
    def __del__(self):
        shutdown()

    # --------------------------------------------------------------------------------------------------------
    #  Define helper short cuts to log at the standard levels:
    def debug(self, message):
        self._std_logger.debug(message)

    def info(self, message):
        self._std_logger.info(message)

    def warning(self, message):
        self._std_logger.warning(message)

    def error(self, message):
        self._std_logger.error(message)

    def exception(self, message):
        self._std_logger.exception(message)

    def critical(self, message):
        self._std_logger.critical(message)


# ======================================================================================================================
def function_logger(func):
    def logged(*args, **kwargs):
        function_name = func.__name__.ljust(24)
        getLogger().info(
            f"Begin '{function_name}' arguments - {args} keyword arguments - {kwargs}"
        )
        result = func(*args, **kwargs)
        getLogger().info(f"End   '{function_name}' returns   - {result}")
        return result

    return logged
