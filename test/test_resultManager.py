from pathlib import Path
import pytest
import sys
import random

src_path = Path(__file__).resolve().parent.parent / 'src'
db_path = src_path / 'Database'
class_path = src_path / 'Classes'
sys.path.append(str(src_path))
sys.path.append(str(db_path))
sys.path.append(str(class_path))

from Classes.result import Result
from Database.databaseManager import DatabaseManager
from Database.resultManager import ResultManager


@pytest.fixture()
def testResultManager():

    testDB = DatabaseManager("Test_DB.db")
    testManager = ResultManager(testDB.databaseConnection)
    yield testManager
    testDB.deleteDatabase()


@pytest.fixture()
def resultSampleSet():

    set = []
    for season in range(random.randint(3, 6)):
        for event in range(random.randint(3, 8)):
            possibleQualiPositions = [i for i in range(20)]
            possibleRacePositions = [j for j in range(20)]
            possibleDrivers = [k for k in range(20)]
            random.shuffle(possibleQualiPositions)
            random.shuffle(possibleRacePositions)
            random.shuffle(possibleDrivers)
            for team in range(10):
                for _ in range(2):
                    set.append(Result((
                        season,
                        event,
                        possibleDrivers.pop(),
                        team,
                        possibleQualiPositions.pop(),
                        69, possibleRacePositions.pop(),
                        42,
                        random.randint(1, 4),
                        0
                    )))
    return set


def testInsertAndGetResult(testResultManager, resultSampleSet):

    # ACT
    insertedResult = random.choice(resultSampleSet)
    testResultManager.insertResult(insertedResult)
    fetchedResult = testResultManager.getRoundResultForDriver(
        insertedResult.seasonNo,
        insertedResult.roundNo,
        insertedResult.driver)
    # ASSERT
    assert insertedResult.toTuple() == fetchedResult.toTuple()

def testGetSeasonResultsForDriver(testResultManager, resultSampleSet):

    # ACT
    for result in resultSampleSet:
        testResultManager.insertResult(result)
    randomResult = random.choice(resultSampleSet)
    fetchedResults = testResultManager.getSeasonResultsForDriver(randomResult.driver, randomResult.seasonNo)
    # ASSERT
    assert len(fetchedResults) != 0
    for result in fetchedResults:
        assert result.driver == randomResult.driver and result.seasonNo == randomResult.seasonNo 

def testGetAllResultsForDriver(testResultManager, resultSampleSet):

    # ACT
    for result in resultSampleSet:
        testResultManager.insertResult(result)
    randomResult = random.choice(resultSampleSet)
    fetchedResults = testResultManager.getAllResultsForDriver(randomResult.driver)
    # ASSERT
    assert len(fetchedResults) != 0
    for result in fetchedResults:
        assert result.driver == randomResult.driver

def testGetResults(testResultManager, resultSampleSet):

    # ACT
    for result in resultSampleSet:
        testResultManager.insertResult(result)
    fetchedResults = testResultManager.getResults()
    # ASSERT
    assert len(fetchedResults) == len(resultSampleSet)
    for i in range(len(resultSampleSet)):
        assert resultSampleSet[i].toTuple() == fetchedResults[i].toTuple()


def testGetResultsForTeam(testResultManager, resultSampleSet):

    # ACT
    for result in resultSampleSet:
        testResultManager.insertResult(result)
    fetchedTeamResults = testResultManager.getAllResultsForTeam(1)
    # ASSERT
    assert len(fetchedTeamResults) != 0
    for result in fetchedTeamResults:
        assert result.team == 1


def testGetSeasonResultsForTeam(testResultManager, resultSampleSet):

    # ACT
    for result in resultSampleSet:
        testResultManager.insertResult(result)
    fetchedTeamResults = testResultManager.getSeasonResultsForTeam(1, 2)
     # ASSERT
    assert len(fetchedTeamResults) != 0
    for result in fetchedTeamResults:
        assert result.team == 1 and result.seasonNo == 2



def testGetRoundResultsForTeam(testResultManager, resultSampleSet):

    # ACT
    for result in resultSampleSet:
        testResultManager.insertResult(result)
    fetchedTeamResults = testResultManager.getRoundResultsForTeam(1, 2, 1)
    assert len(fetchedTeamResults) != 0
     # ASSERT
    for result in fetchedTeamResults:
        assert result.team == 1 and result.roundNo == 2 and result.seasonNo == 1

def testGetRoundResults(testResultManager, resultSampleSet):

    # ACT
    for result in resultSampleSet:
        testResultManager.insertResult(result)
    randomResult = random.choice(resultSampleSet)
    fetchedResults = testResultManager.getResultsForEvent(randomResult.seasonNo, randomResult.roundNo)
    # ASSERT
    assert len(fetchedResults) != 0
    for result in fetchedResults:
        assert result.roundNo == randomResult.roundNo and result.seasonNo == randomResult.seasonNo

def testGetSeasonResults(testResultManager, resultSampleSet):

    # ACT
    for result in resultSampleSet:
        testResultManager.insertResult(result)
    randomResult = random.choice(resultSampleSet)
    fetchedResults = testResultManager.getResultsForSeason(randomResult.seasonNo)
    # ASSERT
    assert len(fetchedResults) != 0
    for result in fetchedResults:
        assert result.seasonNo == randomResult.seasonNo

def testUpdateResult(testResultManager, resultSampleSet):

    # ACT
    randomResult = random.choice(resultSampleSet)
    unchangedResult = random.choice(resultSampleSet)
    for result in resultSampleSet:
        testResultManager.insertResult(result)
    targetResult: Result = testResultManager.getRoundResultForDriver(randomResult.seasonNo, randomResult.roundNo, randomResult.driver)
    targetResult.team = 6
    targetResult.racePosition = 4
    targetResult.qualiPosition = 5
    testResultManager.updateResult(targetResult)
    fetchedResult = testResultManager.getRoundResultForDriver(randomResult.seasonNo, randomResult.roundNo, randomResult.driver)
    unchangedFetchedResult = testResultManager.getRoundResultForDriver(unchangedResult.seasonNo, unchangedResult.roundNo, unchangedResult.driver)
    # ASSERT
    assert targetResult.toTuple() == fetchedResult.toTuple()
    assert unchangedFetchedResult.toTuple() == unchangedResult.toTuple()


def testDeleteResult(testResultManager, resultSampleSet):

    # ACT
    deletedResult: Result = random.choice(resultSampleSet)
    for result in resultSampleSet:
        testResultManager.insertResult(result)
    testResultManager.deleteResult(deletedResult.seasonNo, deletedResult.roundNo, deletedResult.driver)
    fetchedResult = testResultManager.getRoundResultForDriver(deletedResult.seasonNo, deletedResult.roundNo, deletedResult.driver)
    fetchedResults = testResultManager.getResults()
    # ASSERT
    assert fetchedResult is None
    assert len(fetchedResults) == len(resultSampleSet) - 1
