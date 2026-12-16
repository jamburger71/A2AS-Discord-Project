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
        results = self.bot.resultManager.getResultsForSeason(season)
        for result in results:
            points = result.getPoints(oldSeason)
            standingsDriver[result.driver] += points
            standingsTeam[result.team] += points
        return standingsDriver, standingsTeam
