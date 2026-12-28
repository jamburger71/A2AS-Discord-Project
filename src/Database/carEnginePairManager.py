import sqlite3
from contextlib import closing

from Classes.engine import Engine
from Classes.car import Car

TABLENAME = "CarEnginePairs"
CARTABLENAME = "CarData"
ENGINETABLENAME = "EngineData"
CARID = "ID"
ENGINEID = "EngineID"


class CarEnginePairManager:

    def __init__(self, databaseConnection: sqlite3.Connection):

        self.databaseConnection: sqlite3.Connection = databaseConnection

        with closing(self.databaseConnection.cursor()) as cursor:
            cursor.execute(f"""
                CREATE TABLE IF NOT EXISTS {TABLENAME} (
                {CARID} INT NOT NULL,
                {ENGINEID} INT NOT NULL,
                FOREIGN KEY ({CARID}) REFERENCES {CARTABLENAME}(ID),
                FOREIGN KEY ({ENGINEID}) REFERENCES {ENGINETABLENAME}(ID),
                PRIMARY KEY ({CARID}, {ENGINEID})
                )
            """)

    def addPair(self, carID, engineID):

        with closing(self.databaseConnection.cursor()) as cursor:
            query = f"INSERT INTO {TABLENAME} VALUES (?, ?)"
            params = (carID, engineID)
            cursor.execute(query, params)
            
    def getPair(self, carID, engineID):

        with closing(self.databaseConnection.cursor()) as cursor:
            query = f"SELECT * FROM {TABLENAME} WHERE {CARID} = ? AND {ENGINEID} = ?"
            params = (carID, engineID)
            cursor.execute(query, params)
            return cursor.fetchone()

    def getEnginesForCar(self, carID) -> list[Engine]:

        with closing(self.databaseConnection.cursor()) as cursor:
            query = f"""
                SELECT {ENGINETABLENAME}.* FROM {ENGINETABLENAME}
                INNER JOIN {TABLENAME} ON {TABLENAME}.{ENGINEID} = {ENGINETABLENAME}.ID
                WHERE {TABLENAME}.{CARID} = ?"""
            params = (carID, )
            cursor.execute(query, params)
            return [Engine(engine) for engine in cursor.fetchall()]

    def getCarsForEngine(self, engineID) -> list[Car]:

        with closing(self.databaseConnection.cursor()) as cursor:
            query = f"""
                SELECT {CARTABLENAME}.* FROM {CARTABLENAME}
                INNER JOIN {TABLENAME} ON {TABLENAME}.{CARID} = {CARTABLENAME}.ID
                WHERE {TABLENAME}.{ENGINEID} = ?"""
            params = (engineID, )
            cursor.execute(query, params)
            return [Car(car) for car in cursor.fetchall()]

    def deletePair(self, carID, engineID):

        with closing(self.databaseConnection.cursor()) as cursor:
            query = f"""DELETE FROM {TABLENAME}
                WHERE {CARID} = ?
                AND {ENGINEID} = ?"""
            params = (carID, engineID)
            cursor.execute(query, params)
            self.databaseConnection.commit()
