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

from Classes.team import Team
from Database.databaseManager import DatabaseManager
from Database.teamManager import TeamManager


@pytest.fixture()
def testTeamManager():

    testDB = DatabaseManager("Test_DB.db")
    testManager = TeamManager(testDB.databaseConnection)
    yield testManager
    testDB.deleteDatabase()


@pytest.fixture()
def teamSampleSet():
    
    set = []

    set.append(Team((1, "Test1", "desc", "UK", 1, "engine", "car", 1, 2, 300000, 0, 0, 1, 1, 2, 3, True)))
    set.append(Team((2, "Test2", "desc", "UK", 2, "engine", "car", 3, 4, 300000, 0, 0, 1, 1, 2, 3, True)))
    set.append(Team((3, "Test3", "desc", "UK", 3, "engine", "car", 5, 6, 300000, 0, 0, 1, 1, 2, 3, True)))
    set.append(Team((4, "Test4", "desc", "UK", 4, "engine", "car", 7, 8, 300000, 0, 0, 1, 1, 2, 3, True)))

    return set


def testGetAndInsertTeam(testTeamManager, teamSampleSet):

    # ACT
    for team in teamSampleSet:
        testTeamManager.insertTeam(team)
    randomTeam = random.choice(teamSampleSet)
    fetchedTeam = testTeamManager.getTeamByID(randomTeam.ID)
    fetchedTeam2 = testTeamManager.getTeamByOwner(randomTeam.ownerID)
    fetchedTeam3 = testTeamManager.getTeamByDriver(randomTeam.driverOne)
    # ASSERT
    assert fetchedTeam.toTuple() == randomTeam.toTuple()
    assert fetchedTeam2.toTuple() == randomTeam.toTuple()
    assert fetchedTeam3.toTuple() == randomTeam.toTuple()


def testGetTeams(testTeamManager, teamSampleSet):

    # ACT
    for team in teamSampleSet:
        testTeamManager.insertTeam(team)
    fetchedTeams = testTeamManager.getTeams()
    # ASSERT
    assert len(teamSampleSet) == len(fetchedTeams)
    for i in range(len(teamSampleSet)):
        assert teamSampleSet[i].toTuple() == fetchedTeams[i].toTuple()


def testUpdateTeam(testTeamManager, teamSampleSet):

    # ACT
    for team in teamSampleSet:
        testTeamManager.insertTeam(team)
    randomTeam = random.choice(teamSampleSet)
    randomTeam.name = "Updated Name"
    randomTeam.desc = "Updated Desc"
    randomTeam.nationality = "Updated Nationality"
    randomTeam.engine = "Updated Engine"
    randomTeam.car = "Updated Car"
    testTeamManager.updateTeam(randomTeam)
    fetchedTeam = testTeamManager.getTeamByID(randomTeam.ID)
    # ASSERT
    assert fetchedTeam.toTuple() == randomTeam.toTuple()


def testDeleteTeam(testTeamManager, teamSampleSet):

    # ACT
    for team in teamSampleSet:
        testTeamManager.insertTeam(team)
    randomTeam = random.choice(teamSampleSet)
    testTeamManager.deleteTeam(randomTeam.ID)
    fetchedTeam = testTeamManager.getTeamByID(randomTeam.ID)
    # ASSERT
    assert fetchedTeam is None