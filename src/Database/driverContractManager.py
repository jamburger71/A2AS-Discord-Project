import sqlite3
from contextlib import closing

from Classes.contract import Contract

TABLENAME = "DriverContractData"
DRIVERTABLENAME = "DriverData"
TEAMTABLENAME = "TeamData"
ID = "ID"
DRIVERID = "DriverID"
TEAMID = "TeamID"
SLOT = "Slot"
LENGTH = "Length"
REMAINING = "Remaining"
ACTIVE = "Active"


class DriverContractManager:

    def __init__(self, databaseConnection: sqlite3.Connection):

        self.databaseConnection = databaseConnection
        with closing(databaseConnection.cursor()) as cursor:
            cursor.execute(f"""
                CREATE TABLE IF NOT EXISTS {TABLENAME} (
                {ID} INT PRIMARY KEY,
                {DRIVERID} INT,
                {TEAMID} INT,
                {SLOT} INT,
                {LENGTH} INT,
                {REMAINING} INT,
                {ACTIVE} INT,
                FOREIGN KEY ({DRIVERID}) REFERENCES {DRIVERTABLENAME}(ID),
                FOREIGN KEY ({TEAMID}) REFERENCES {TEAMTABLENAME}(ID))
            """)

    def insertContract(self, contract: Contract):

        with closing(self.databaseConnection.cursor()) as cursor:
            query = f"""INSERT INTO {TABLENAME} VALUES (?, ?, ?, ?, ?, ?, ?)"""
            params = contract.toTuple()
            cursor.execute(query, params)

    def getContract(self, contractID: int) -> Contract | None:

        with closing(self.databaseConnection.cursor()) as cursor:
            query = f"SELECT * FROM {TABLENAME} WHERE {ID} = ?"
            params = (contractID, )
            cursor.execute(query, params)
            return Contract.new(cursor.fetchone())

    def getActiveContracts(self) -> list[Contract]:

        with closing(self.databaseConnection.cursor()) as cursor:
            cursor.execute(f"SELECT * FROM {TABLENAME} WHERE {ACTIVE} = 1")
            return [Contract(contract) for contract in cursor.fetchall()]

    def getAllContracts(self) -> list[Contract]:

        with closing(self.databaseConnection.cursor()) as cursor:
            cursor.execute(f"SELECT * FROM {TABLENAME}")
            return [Contract(contract) for contract in cursor.fetchall()]

    def getActiveTeamContract(self, teamID: int, slot: int) -> Contract | None:

        with closing(self.databaseConnection.cursor()) as cursor:
            query = f"""
                SELECT * FROM {TABLENAME}
                WHERE {TEAMID} = ?
                AND {SLOT} = ?
                AND {ACTIVE} = 1
                """
            params = (teamID, slot)
            cursor.execute(query, params)
            return Contract.new(cursor.fetchone())

    def getActiveTeamContracts(self, teamID: int) -> list[Contract]:

        with closing(self.databaseConnection.cursor()) as cursor:
            query = f"SELECT * FROM {TABLENAME} WHERE {TEAMID} = ? AND {ACTIVE} = 1"
            params = (teamID, )
            cursor.execute(query, params)
            return [Contract(contract) for contract in cursor.fetchall()]

    def getAllTeamContracts(self, teamID: int) -> list[Contract]:

        with closing(self.databaseConnection.cursor()) as cursor:
            query = f"SELECT * FROM {TABLENAME} WHERE {TEAMID} = ?"
            params = (teamID, )
            cursor.execute(query, params)
            return [Contract(contract) for contract in cursor.fetchall()]

    def getActiveDriverContract(self, driverID: int) -> Contract | None:

        with closing(self.databaseConnection.cursor()) as cursor:
            query = f"SELECT * FROM {TABLENAME} WHERE {DRIVERID} = ? AND {ACTIVE} = 1"
            params = (driverID, )
            cursor.execute(query, params)
            return Contract.new(cursor.fetchone())

    def getAllDriverContracts(self, driverID: int) -> list[Contract]:

        with closing(self.databaseConnection.cursor()) as cursor:
            query = f"SELECT * FROM {TABLENAME} WHERE {DRIVERID} = ?"
            params = (driverID, )
            cursor.execute(query, params)
            return [Contract(contract) for contract in cursor.fetchall()]

    def matureAllActiveContracts(self) -> list[Contract]:

        with closing(self.databaseConnection.cursor()) as cursor:
            cursor.execute(f"""
                UPDATE {TABLENAME}
                SET {REMAINING} = {REMAINING} - 1
                WHERE {ACTIVE} = 1
                AND {REMAINING} > 0
                """)
            self.databaseConnection.commit()

            cursor.execute(f"""
                SELECT * FROM {TABLENAME}
                WHERE {REMAINING} = 0
                AND {ACTIVE} = 1
                """)
            expiredContracts = [Contract(contract) for contract in cursor.fetchall()]

            cursor.execute(f"""
                UPDATE {TABLENAME}
                SET {ACTIVE} = 0
                WHERE {REMAINING} = 0
                AND {ACTIVE} = 1
                """)
            self.databaseConnection.commit()
            return expiredContracts

    def endContract(self, contractID: int):

        with closing(self.databaseConnection.cursor()) as cursor:
            query = f"UPDATE {TABLENAME} SET {ACTIVE} = 0 WHERE {ID} = ?"
            params = (contractID, )
            cursor.execute(query, params)
            self.databaseConnection.commit()

    def extendContract(self, contractID: int, duration: int):

        with closing(self.databaseConnection.cursor()) as cursor:
            query = f"""
                UPDATE {TABLENAME}
                SET {REMAINING} = {REMAINING} + ?,
                {LENGTH} = {LENGTH} + ?
                WHERE {ID} = ?
                """
            params = (duration, duration, contractID)
            cursor.execute(query, params)
            self.databaseConnection.commit()

    def getContracts(self) -> list[Contract]:

        with closing(self.databaseConnection.cursor()) as cursor:
            cursor.execute(f"SELECT * FROM {TABLENAME}")
            return [Contract(contract) for contract in cursor.fetchall()]

    def editContract(self, contract: Contract):

        with closing(self.databaseConnection.cursor()) as cursor:
            query = f"""
                UPDATE {TABLENAME}
                SET ({ID}, {DRIVERID}, {TEAMID}, {SLOT}, {LENGTH}, {REMAINING}, {ACTIVE})
                = (?, ?, ?, ?, ?, ?, ?)
                WHERE {ID} = ?
                """
            params = contract.toTuple() + (contract.ID, )
            cursor.execute(query, params)
            self.databaseConnection.commit()

    def deleteContract(self, contractID: int):

        with closing(self.databaseConnection.cursor()) as cursor:
            query = f"DELETE FROM {TABLENAME} WHERE {ID} = ?"
            params = (contractID, )
            cursor.execute(query, params)
            self.databaseConnection.commit()
