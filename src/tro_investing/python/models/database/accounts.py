"""
accounts.py
Model for managing account information in the database.
"""

from dataclasses import dataclass

#  from fire_starter import function_logger, getLogger

# ======================================================================================================================


@dataclass
class Account:
    _account_id: int
    _account_name: str
    _account_type: str

    def __init__(self, account_id=0, account_name="", account_type="unknown"):
        self._account_id = account_id
        self._account_name = account_name
        self._account_type = account_type


# ======================================================================================================================


class AccountsTable:
    _database_connection: any

    # ------------------------------------------------------------------------------------------------------------------
    def __init__(self, database_connection: any):
        #  self._logger = getLogger()
        self._database_connection = database_connection

    def __str__(self):
        return "AccountsTable"

    def __repr__(self):
        return "AccountsTable"

    # ----------------------------------------------------------------------
    def insert(self, account: Account):

        sql = "INSERT INTO tro.accounts VALUES (DEFAULT, %s, %s) RETURNING account_id"

        with self._database_connection.cursor() as cursor:
            cursor.execute(sql, (account._account_name, account._account_type))
            account_id = cursor.fetchone()[0]

        return account_id

    # ----------------------------------------------------------------------
    def select_by_name(self, account_name: str) -> Account:
        sql = "SELECT account_id, account_type \
                 FROM tro.accounts \
                WHERE account_name = %s"

        with self._database_connection.cursor() as cursor:
            cursor.execute(sql, (account_name,))
            results = cursor.fetchone()

        return Account(results[0], account_name, results[1]) if results else None

    # ----------------------------------------------------------------------
    def check_for_new_accounts(self, dataframe):
        new_account_names = []

        for df_account_name in dataframe["Account"].unique():
            if self.select_by_name(df_account_name) is None:
                new_account_names.append(df_account_name)

        return new_account_names


# ======================================================================================================================
