import sqlite3
from contextlib import closing

from Classes.contract import Contract

TABLENAME = "DriverContractData"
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
                {ACTIVE} INT)
            """)

    def insertContract(contract: Contract):

        with closing(self.databaseConnection.cursor()) as cursor:
            query = f"""INSERT INTO {TABLENAME} VALUES (?, ?, ?, ?, ?, ?, ?)"""
            params = contract.toTuple()
            cursor.execute(query, params)