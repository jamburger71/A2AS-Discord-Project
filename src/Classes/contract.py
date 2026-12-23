class Contract:

    def __init__(self, dbinput):
        
        self.ID: int = dbinput[0]
        self.driverID: int = dbinput[1]
        self.teamID: int = dbinput[2]
        self.slot: int = dbinput[3]
        self.length: int = dbinput[4]
        self.remaining: int = dbinput[5]
        self.active: bool = dbinput[6]

    def toTuple(self) -> tuple:

        return (
            self.ID,
            self.driverID,
            self.teamID,
            self.slot,
            self.length,
            self.remaining,
            self.active
        )
    
    @classmethod
    def new(cls, dbinput):
        
        if dbinput is None:
            return None
        return cls(dbinput)