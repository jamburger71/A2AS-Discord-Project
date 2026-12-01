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

from Classes.trackLayout import TrackLayout
from Database.databaseManager import DatabaseManager
from Database.trackLayoutManager import TrackLayoutManager


@pytest.fixture()
def testTrackLayoutManager():

    testDB = DatabaseManager("Test_DB.db")
    testManager = TrackLayoutManager(testDB.databaseConnection)
    yield testManager
    testDB.deleteDatabase()


@pytest.fixture()
def trackLayoutSampleSet():
    
    set = []
    
    set.append(TrackLayout(("track1_national", "trackID1", "Test Track Layout 1", "Test Track 1 Layout 1", 2000, 2400, 14)))
    set.append(TrackLayout(("track1_gp", "trackID1", "Test Track Layout 2", "Test Track 1 Layout 2", 2000, 3000, 18)))
    set.append(TrackLayout(("track1_moto", "trackID1", "Test Track Layout 3", "Test Track 1 Layout 3", 2000, 3769, 25)))
    set.append(TrackLayout(("track2_international", "trackID2", "Test Track Layout 1", "Test Track 2 Layout 1", 2015, 2400, 15)))
    set.append(TrackLayout(("track2_endurance", "trackID2", "Test Track Layout 2", "Test Track 2 Layout 2", 2021, 3000, 22)))

    return set

def testGetAndInsertTrackLayout(testTrackLayoutManager, trackLayoutSampleSet):

    # ACT
    insertedTrackLayout = random.choice(trackLayoutSampleSet)
    testTrackLayoutManager.insertTrackLayout(insertedTrackLayout)
    fetchedTrackLayout = testTrackLayoutManager.getTrackLayout(insertedTrackLayout.id)

    # ASSERT
    assert insertedTrackLayout.toTuple() == fetchedTrackLayout.toTuple()

def testGetAllTrackLayouts(testTrackLayoutManager, trackLayoutSampleSet):

    # ACT
    for trackLayout in trackLayoutSampleSet:
        testTrackLayoutManager.insertTrackLayout(trackLayout)
    fetchedResults = testTrackLayoutManager.getTrackLayouts()

    # ASSERT
    assert len(trackLayoutSampleSet) == len(fetchedResults)
    for i in range(len(trackLayoutSampleSet)):
        assert trackLayoutSampleSet[i].toTuple() == fetchedResults[i].toTuple()

def testGetTrackLayoutsForTrack(testTrackLayoutManager, trackLayoutSampleSet):

    # ACT
    for trackLayout in trackLayoutSampleSet:
        testTrackLayoutManager.insertTrackLayout(trackLayout)
    fetchedResults = testTrackLayoutManager.getTrackLayoutsForTrack("trackID1")

    # ASSERT
    assert len(fetchedResults) == 3
    for i in range(len(fetchedResults)):
        assert fetchedResults[i].track == "trackID1"

def testUpdateTrackLayout(testTrackLayoutManager, trackLayoutSampleSet):

    # ACT
    for trackLayout in trackLayoutSampleSet:
        testTrackLayoutManager.insertTrackLayout(trackLayout)
    updatedTrackLayout = testTrackLayoutManager.getTrackLayout(trackLayoutSampleSet[0].id)
    updatedTrackLayout.name = "Updated Track Layout Name"
    updatedTrackLayout.description = "Updated Track Layout Description"
    testTrackLayoutManager.updateTrackLayout(updatedTrackLayout)
    fetchedTrackLayout = testTrackLayoutManager.getTrackLayout(updatedTrackLayout.id)

    # ASSERT
    assert updatedTrackLayout.toTuple() == fetchedTrackLayout.toTuple()
    
def testDeleteTrackLayout(testTrackLayoutManager, trackLayoutSampleSet):

    # ACT
    for trackLayout in trackLayoutSampleSet:
        testTrackLayoutManager.insertTrackLayout(trackLayout)
    deletedTrackLayout = random.choice(trackLayoutSampleSet)
    testTrackLayoutManager.deleteTrackLayout(deletedTrackLayout.id)
    fetchedTrackLayouts = testTrackLayoutManager.getTrackLayouts()

    # ASSERT
    assert len(fetchedTrackLayouts) == len(trackLayoutSampleSet) - 1
    for trackLayout in fetchedTrackLayouts:
        assert trackLayout.id != deletedTrackLayout.id