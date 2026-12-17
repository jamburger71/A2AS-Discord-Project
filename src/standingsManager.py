from Classes.myBot import MyBot
from Classes.result import Result
from Classes.team import Team
from Classes.driver import Driver


class standingsManager:

    def __init__(self, bot: MyBot):

        self.bot: MyBot = bot

        self.calculateStandings()

    def calculateStandings(self):

        season = self.bot.keyValManager.getKeyVal("CurrentSeason")
        if season is None:
            return
        currentSeason = self.bot.seasonManager.getSeason(season)
        if currentSeason is None:
            return

        self.currentSeasonStandingsDrivers = {}
        self.currentSeasonStandingsTeams = {}

        seasonResults = self.bot.resultManager.getResultsForSeason(season)
        for result in seasonResults:
            points = result.getPoints(currentSeason)
            self.currentSeasonStandingsDrivers[result.driver] += points
            self.currentSeasonStandingsTeams[result.team] += points

    def getStandingsForEarlierSeason(self, season: int) -> tuple[dict, dict] | None:

        standingsDriver = {}
        standingsTeam = {}
        oldSeason = self.bot.seasonManager.getSeason(season)
        if oldSeason is None:
            return
        results: list[Result] = self.bot.resultManager.getResultsForSeason(season)
        for result in results:
            points = result.getPoints(oldSeason)
            standingsDriver[result.driver] += points
            standingsTeam[result.team] += points
        return standingsDriver, standingsTeam

    def getSortedDriverStandings(self) -> list[tuple[Driver, int]]:

        sortedList = list(self.currentSeasonStandingsDrivers.items())
        sortedList.sort(key=lambda tup: tup[1])
        for index, element in enumerate(sortedList):
            driver = self.bot.driverManager.getDriver(element[0])
            sortedList[index] = (driver, element[1])
        return sortedList

    def getSortedTeamStandings(self) -> list[tuple[Team, int]]:

        sortedList = list(self.currentSeasonStandingsTeams.items())
        sortedList.sort(key=lambda tup: tup[1])
        for index, element in enumerate(sortedList):
            team = self.bot.teamManager.getTeamByID(element[0])
            sortedList[index] = (team, element[1])
        return sortedList

    def getDriverPositionAndPoints(self, driverID) -> tuple[int, int] | None:

        sortedStandings = self.getSortedDriverStandings()
        for pos, driver in enumerate(sortedStandings):
            if driver[0] == driverID:
                return (pos+1, driver[1])
        return None

    def getTeamPositionAndPoints(self, teamID) -> tuple[int, int] | None:

        sortedStandings = self.getSortedTeamStandings()
        for pos, team in enumerate(sortedStandings):
            if team[0] == teamID:
                return (pos+1, team[1])
        return None
