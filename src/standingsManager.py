from Classes.myBot import MyBot
from Classes.result import Result
from Classes.team import Team
from Classes.driver import Driver


class StandingsManager:
    
    currentSeasonStandingsDrivers: dict[int, int] = {}
    currentSeasonStandingsTeams: dict[int, int] = {}

    @classmethod
    def calculateStandings(cls, bot: MyBot):

        season = bot.keyValManager.getKeyVal("CurrentSeason")
        if season is None:
            return
        currentSeason = bot.seasonManager.getSeason(season)
        if currentSeason is None:
            return

        cls.currentSeasonStandingsDrivers = {}
        cls.currentSeasonStandingsTeams = {}

        seasonResults = bot.resultManager.getResultsForSeason(season)
        for result in seasonResults:
            points = result.getPoints(currentSeason)
            cls.currentSeasonStandingsDrivers[result.driver] += points
            cls.currentSeasonStandingsTeams[result.team] += points

    @classmethod
    def getStandingsForEarlierSeason(cls, bot: MyBot, season: int) -> tuple[dict, dict] | None:

        standingsDriver = {}
        standingsTeam = {}
        oldSeason = bot.seasonManager.getSeason(season)
        if oldSeason is None:
            return
        results: list[Result] = bot.resultManager.getResultsForSeason(season)
        for result in results:
            points = result.getPoints(oldSeason)
            standingsDriver[result.driver] += points
            standingsTeam[result.team] += points
        return standingsDriver, standingsTeam

    @classmethod
    def getSortedDriverStandings(cls, bot: MyBot) -> list[tuple[Driver, int]]:

        sortedList = list(cls.currentSeasonStandingsDrivers.items())
        sortedDriverList = []
        sortedList.sort(key=lambda tup: tup[1])
        for element in sortedList:
            driver = bot.driverManager.getDriver(element[0])
            sortedDriverList.append((driver, element[1]))
        return sortedDriverList

    @classmethod
    def getSortedTeamStandings(cls, bot: MyBot) -> list[tuple[Team, int]]:

        sortedList = list(cls.currentSeasonStandingsTeams.items())
        sortedList.sort(key=lambda tup: tup[1])
        convertedList = []
        for element in enumerate(sortedList):
            team = bot.teamManager.getTeamByID(element[0])
            convertedList.append((team, element[1]))
        return convertedList

    @classmethod
    def getDriverPositionAndPoints(cls, bot: MyBot, driverID) -> tuple[int, int] | None:

        sortedStandings = cls.getSortedDriverStandings(bot)
        for pos, driver in enumerate(sortedStandings):
            if driver[0] == driverID:
                return (pos+1, driver[1])
        return None

    @classmethod
    def getTeamPositionAndPoints(cls, bot: MyBot, teamID) -> tuple[int, int] | None:

        sortedStandings = cls.getSortedTeamStandings(bot)
        for pos, team in enumerate(sortedStandings):
            if team[0] == teamID:
                return (pos+1, team[1])
        return None
