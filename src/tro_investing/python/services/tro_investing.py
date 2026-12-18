"""
tro_investing.tro_investing.py

"""

from datetime import timedelta
from pathlib import Path
from time import sleep

from python.services.investing_transactions_processor import InvestingTransactionsProcessor
from python.services.std_dbconn import get_database_connection
from python.services.std_report import StdReport
from python.services.version import get_version
from schedule import every, idle_seconds, run_pending

from fire_starter import StdApp, function_logger


# ======================================================================================================================
class TroInvesting(StdApp):
    def __init__(self) -> None:
        super().__init__("tro_investing", get_version())

    # ------------------------------------------------------------------------------------------------------------------
    #  Dunder methods

    def __repr__(self) -> str:
        return "TroInvesting"

    def __str__(self) -> str:
        return "TroInvesting"

    # ------------------------------------------------------------------------------------------------------------------
    """
    This method uses the Python schedule module to run the main loop of the application. It checks for
    new investing files to process at regular intervals, as specified by the RUN_INTERVAL environment variable.

    The loop continues until the total run duration, specified by the RUN_DURATION environment variable, has elapsed.
    """

    @function_logger
    def run(self) -> int:
        self._logger.info("  Processing has started\n")

        #  stop_time - the time at which the loop will stop running.
        run_duration = self._settings.get("run_duration", "1440")  #  default to 1440 minutes (24 hours) if not set
        stop_time = timedelta(minutes=int(run_duration))

        #  every - how often to run the process_investing_file function.
        run_interval = self._settings.get("run_interval", "60")  #  default to 60 minutes if not set
        every(int(run_interval)).minutes.until(stop_time).do(self.process_investing_file)

        #  wait 5 seconds before starting to allow any initial setup to complete.
        delay = 1

        while delay:
            sleep(delay)  # sleep until the next processing is due

            self._logger.info("  Checking for new files...\n")
            run_pending()

            delay = idle_seconds()  # seconds until the next cycle is due

        self._logger.info("  Run duration has elapsed. Exiting.\n")

        return 0

    # ------------------------------------------------------------------------------------------------------------------
    @function_logger
    def process_investing_file(self) -> int:
        #  Search for investing files to process. If none are found, log a message and return.
        file_list = self.search_for_investing_files()
        if len(file_list) == 0:
            self._logger.info("No files to process.\n")
            return 0

        #  Create a report file to log the processing of the investing file.
        report = StdReport(self._app_name, self._version, Path.cwd() / "reports")
        report.print_header()

        #  Create a database connection using the settings from the app's configuration.
        try:
            database_connection = get_database_connection(
                self._settings["db_host"],
                self._settings["db_port"],
                self._settings["db_name"],
                self._settings["db_user"],
                self._settings["db_password"],
            )
        except Exception as e:
            #  self._logger.error(f"Error occurred while connecting to database: {e}")
            self._logger.exception(e)
            raise

        file = file_list[0]
        report.report(f"\nProcessing file {file}\n")

        invest_trans_processor = InvestingTransactionsProcessor(report, database_connection, file)

        rc = invest_trans_processor.process_file()

        #  Rename the processed file to have a .bkp suffix so it is not processed again.
        new_file_path = f"{file}.bkp"
        file.rename(new_file_path)

        report.print_footer(0)
        del report  #  close the report file

        return rc

    # ------------------------------------------------------------------------------------------------------------------
    #  The files to process are expected to be in the stage directory,
    #  and have a name that starts with "invest" and have a suffix of ".xlsx".
    # ------------------------------------------------------------------------------------------------------------------
    @function_logger
    def search_for_investing_files(self) -> list[Path]:
        file_list = []

        stage_dir_path = Path.cwd() / "stage"

        for stage_file in stage_dir_path.iterdir():
            if stage_file.name[:6] == "invest" and stage_file.suffix == ".xlsx":
                file_list.append(stage_file)

        return file_list
