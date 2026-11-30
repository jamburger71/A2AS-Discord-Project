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
    for season in range(1, random.randint(3, 5)):
        for event in range(1, random.randint(3, 6)):
            possibleQualiPositions = [i for i in range(8)]
            possibleRacePositions = [j for j in range(8)]
            possibleDrivers = [k for k in range(8)]
            random.shuffle(possibleQualiPositions)
            random.shuffle(possibleRacePositions)
            random.shuffle(possibleDrivers)
            for team in range(4):
                for _ in range(2):
                    print("Creating result for season: {}, event: {}, driver: {}".format(season, event, possibleDrivers[-1]))
                    set.append(Result((
                        season,
                        event,
                        team,
                        possibleDrivers.pop(),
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


def testGetResults(testResultManager, resultSampleSet):

    # ACT
    for result in resultSampleSet:
        testResultManager.insertResult(result)
    fetchedResults = testResultManager.getResults()
    # ASSERT
    assert len(fetchedResults) == len(resultSampleSet)
    for i in range(len(resultSampleSet)):
        assert resultSampleSet[i].toTuple() == fetchedResults[i].toTuple()


def testUpdateResult(testResultManager, resultSampleSet):

    # ACT
    for result in resultSampleSet:
        testResultManager.insertResult(result)
    targetResult: Result = testResultManager.getResult(3, 3)
    targetResult.driver = 3
    targetResult.team = 6
    targetResult.racePosition = 4
    targetResult.qualiPosition = 5
    testResultManager.updateResult(targetResult)
    fetchedResult = testResultManager.getResult(3, 3)
    unchangedResult = testResultManager.getResult(2, 2)
    # ASSERT
    assert targetResult.toTuple() == fetchedResult.toTuple()
    assert unchangedResult.toTuple() == resultSampleSet[3].toTuple()


def testDeleteResult(testResultManager, resultSampleSet):

    # ACT
    for result in resultSampleSet:
        testResultManager.insertResult(result)
    testResultManager.deleteResult(1)
    fetchedResult = testResultManager.getResult(1)
    fetchedResults = testResultManager.getResults()
    # ASSERT
    assert fetchedResult is None
    assert len(fetchedResults) == len(resultSampleSet) - 1
