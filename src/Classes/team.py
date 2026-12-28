import random


class Team:

    def __init__(self, databaseData: tuple):

        self.ID: int = databaseData[0]
        self.name: str = databaseData[1]
        self.desc: str = databaseData[2]
        self.nationality: str = databaseData[3]
        self.ownerID: str = databaseData[4]
        self.engine: str | None = databaseData[5]
        self.car: str | None = databaseData[6]
        self.driverOne: int | None = databaseData[7]
        self.driverTwo: int | None = databaseData[8]
        self.currentFunds: int = databaseData[9]
        self.dragUpgrades: int = databaseData[10]
        self.weightUpgrades: int = databaseData[11]
        self.primarySponsor: int | None = databaseData[12]
        self.secondarySponsor1: int | None = databaseData[13]
        self.secondarySponsor2: int | None = databaseData[14]
        self.secondarySponsor3: int | None = databaseData[15]
        self.isActive: bool = databaseData[16]

    @classmethod
    def new(cls, dbinput):
        if dbinput is None:
            return None
        return cls(dbinput)

    @classmethod
    def register(cls, ID: int, name: str, desc: str, nationality: str, ownerID: int, defaultCash: int):
        return cls((ID, name, desc, nationality, ownerID, None, None, None, None, defaultCash, 0, 0, None, None, None, None, True))

    @classmethod
    def randomTeam(cls, teamID):

        teamName = f"{random.choice(possibleTeamStarts)} {random.choice(possibleTeamEnds)}"
        return cls((teamID, teamName, "Desc", "Nation", 0, None, None, None, None, 100000, 0, 0, None, None, None, None, True))

    def toTuple(self) -> tuple:

        return (
            self.ID,
            self.name,
            self.desc,
            self.nationality,
            self.ownerID,
            self.engine,
            self.car,
            self.driverOne,
            self.driverTwo,
            self.currentFunds,
            self.dragUpgrades,
            self.weightUpgrades,
            self.primarySponsor,
            self.secondarySponsor1,
            self.secondarySponsor2,
            self.secondarySponsor3,
            self.isActive
        )


possibleTeamStarts = [
    "Apex",
    "Performance",
    "MacAllister",
    "Adrian",
    "Flawless",
    "Garage 22",
    "ABC",
    "Nova",
    "Stellar",
    "Alpha",
    "Sigma",
    "Gamma",
    "Super",
    "JRC",
    "Pushrod",
    "Pullrod",
    "Pointer",
    "Spaniel"
]
possibleTeamEnds = [
    "Racing Team",
    "Racing",
    "Performance",
    "F1",
    "F1 Team",
    "Motorsport",
    "Motorsports",
    "Competition",
    "Racing Organisation"
]
