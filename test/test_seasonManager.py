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

from Classes.season import Season
from Database.databaseManager import DatabaseManager
from Database.seasonManager import SeasonManager


@pytest.fixture()
def testSeasonManager():

    testDB = DatabaseManager("Test_DB.db")
    testManager = SeasonManager(testDB.databaseConnection)
    yield testManager
    testDB.deleteDatabase()


@pytest.fixture()
def seasonSampleSet():
    
    set = []
    set.append(Season((0, "Test Season 1", "formula_v8_g1", 2005, 1, 1)))
    set.append(Season((1, "Test Season 2", "formula_v8_g1", 2006, 2, 0)))
    set.append(Season((2, "Test Season 3", "formula_v8_g1", 2007, 3, 0)))
    set.append(Season((3, "Test Season 4", "formula_v8_g2", 2008, 3, 0)))
    set.append(Season((4, "Test Season 5", "formula_v8_g2", 2009, 3, 0)))

    return set

def testInsertAndGetSeason(testSeasonManager, seasonSampleSet):

    # ACT
    insertedSeason = random.choice(seasonSampleSet)
    testSeasonManager.insertSeason(insertedSeason)
    fetchedSeason = testSeasonManager.getSeason(insertedSeason.seasonNo)

    # ASSERT
    assert fetchedSeason.toTuple() == insertedSeason.toTuple()

def testGetSeasons(testSeasonManager, seasonSampleSet):

    # ACT
    for season in seasonSampleSet:
        testSeasonManager.insertSeason(season)
    fetchedSeasons = testSeasonManager.getSeasons()

    # ASSERT
    assert len(fetchedSeasons) == len(seasonSampleSet)
    for season in seasonSampleSet:
        assert season.toTuple() in [fetchedSeason.toTuple() for fetchedSeason in fetchedSeasons]

def testUpdateSeason(testSeasonManager, seasonSampleSet):

    # ACT
    insertedSeason = random.choice(seasonSampleSet)
    for season in seasonSampleSet:
        testSeasonManager.insertSeason(season)
    insertedSeason.name = "Updated Season Name"
    testSeasonManager.updateSeason(insertedSeason)
    fetchedSeason = testSeasonManager.getSeason(insertedSeason.seasonNo)

    # ASSERT
    assert fetchedSeason.toTuple() == insertedSeason.toTuple()

def testDeleteSeason(testSeasonManager, seasonSampleSet):

    # ACT
    insertedSeason = random.choice(seasonSampleSet)
    for season in seasonSampleSet:
        testSeasonManager.insertSeason(season)
    testSeasonManager.deleteSeason(insertedSeason.seasonNo)
    fetchedSeason = testSeasonManager.getSeason(insertedSeason.seasonNo)
    fetchedSeasons = testSeasonManager.getSeasons()

    # ASSERT
    assert fetchedSeason is None
    assert len(fetchedSeasons) == len(seasonSampleSet) - 1