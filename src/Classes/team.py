from Classes.sponsor import Sponsor
from Classes.primarySponsor import PrimarySponsor
from Classes.driver import Driver
from Classes.car import Car
from Classes.engine import Engine


class Team:

    def __init__(self, databaseData: tuple):

        self.ID: int = databaseData[0]
        self.name: str = databaseData[1]
        self.desc: str = databaseData[2]
        self.nationality: str = databaseData[3]
        self.ownerID: int = databaseData[4]
        self.engine: Engine | None = databaseData[5]
        self.car: Car | None = databaseData[6]
        self.driverOne: Driver | None = databaseData[7]
        self.driverTwo: Driver | None = databaseData[8]
        self.currentFunds: int = databaseData[9]
        self.dragUpgrades: int = databaseData[10]
        self.weightUpgrades: int = databaseData[11]
        self.primarySponsor: PrimarySponsor | None = databaseData[12]
        self.secondarySponsor1: Sponsor | None = databaseData[13]
        self.secondarySponsor2: Sponsor | None = databaseData[14]
        self.secondarySponsor3: Sponsor | None = databaseData[15]
        self.isActive: bool = databaseData[16]

    @classmethod
    def new(cls, dbinput):
        if dbinput is None:
            return None
        return cls(dbinput)

    @classmethod
    def register(cls, ID: int, name: str, desc: str, nationality: str, ownerID: int, defaultCash: int):
        return cls((ID, name, desc, nationality, ownerID, None, None, None, None, defaultCash, 0, 0, None, None, None, None, True))

    def toTuple(self) -> tuple:

        return (
            self.ID,
            self.name,
            self.desc,
            self.nationality,
            self.ownerID,
            self.engine and self.engine.ID,
            self.car and self.car.ID,
            self.driverOne and self.driverOne.ID,
            self.driverTwo and self.driverTwo.ID,
            self.currentFunds,
            self.dragUpgrades,
            self.weightUpgrades,
            self.primarySponsor and self.primarySponsor.id,
            self.secondarySponsor1 and self.secondarySponsor1.id,
            self.secondarySponsor2 and self.secondarySponsor2.id,
            self.secondarySponsor3 and self.secondarySponsor3.id,
            self.isActive
        )
