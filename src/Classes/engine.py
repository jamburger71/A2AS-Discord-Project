class Engine:

    def __init__(self, dboutput: tuple):

        self.ID = dboutput[0]
        self.model = dboutput[1]
        self.manufacturer = dboutput[2]
        self.year = dboutput[3]
        self.power = dboutput[4]
        self.reliability = dboutput[5]
        self.price = dboutput[6]

    @classmethod
    def new(cls, dbinput: tuple | None):

        if dbinput is None:
            return None
        return cls(dboutput=dbinput)

    def toTuple(self):

        return (
            self.ID,
            self.model,
            self.manufacturer,
            self.year,
            self.power,
            self.reliability,
            self.price
        )

    def asName(self) -> str:

        return f"{self.model} {self.manufacturer}"
