class Track:

    def __init__(self, dboutput: tuple):

        self.id = dboutput[0]
        self.name = dboutput[1]
        self.nickname = dboutput[2]
        self.description = dboutput[3]
        self.country = dboutput[4]
        self.region = dboutput[5]
        self.city = dboutput[6]
        self.dateOpened = dboutput[7]
        
    @classmethod
    def new(cls, dboutput: tuple):
        if dboutput is None:
            return None
        return cls(dboutput)

    def toTuple(self) -> tuple:
        
        return (
            self.id,
            self.name,
            self.nickname,
            self.description,
            self.country,
            self.region,
            self.city,
            self.dateOpened
        )