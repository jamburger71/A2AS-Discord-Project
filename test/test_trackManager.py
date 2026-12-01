from pathlib import Path
import pytest
import sys

src_path = Path(__file__).resolve().parent.parent / 'src'
db_path = src_path / 'Database'
class_path = src_path / 'Classes'
sys.path.append(str(src_path))
sys.path.append(str(db_path))
sys.path.append(str(class_path))

from Classes.track import Track
from Database.databaseManager import DatabaseManager
from Database.trackManager import TrackManager


@pytest.fixture()
def testTrackManager():

    testDB = DatabaseManager("Test_DB.db")
    testManager = TrackManager(testDB.databaseConnection)
    yield testManager
    testDB.deleteDatabase()


@pytest.fixture()
def trackSampleSet():
    
    set = []
    
    set.append(Track(("track1", "Test Track 1", "Track1", "Test Track 1 Description", "Great Britain", "London", "Test City 1", "2020-01-01")))
    set.append(Track(("track2", "Test Track 2", "Track2", "Test Track 2 Description", "United States", "New York", "Test City 2", "2020-01-02")))
    set.append(Track(("track3", "Test Track 3", "Track3", "Test Track 3 Description", "Canada", "Toronto", "Test City 3", "2020-01-03")))
    set.append(Track(("track4", "Test Track 4", "Track4", "Test Track 4 Description", "Australia", "Sydney", "Test City 4", "2020-01-04")))
    
    return set

def testGetAndInsertTrack(testTrackManager, trackSampleSet):

    # ACT
    insertedTrack = trackSampleSet[0]
    testTrackManager.insertTrack(insertedTrack)
    fetchedTrack = testTrackManager.getTrack(insertedTrack.id)

    # ASSERT
    assert insertedTrack.toTuple() == fetchedTrack.toTuple()

def testGetAllTracks(testTrackManager, trackSampleSet):

    # ACT
    for track in trackSampleSet:
        testTrackManager.insertTrack(track)
    fetchedResults = testTrackManager.getTracks()

    # ASSERT
    assert len(trackSampleSet) == len(fetchedResults)
    for i in range(len(trackSampleSet)):
        assert trackSampleSet[i].toTuple() == fetchedResults[i].toTuple()

def testUpdateTrack(testTrackManager, trackSampleSet):

    # ACT
    insertedTrack = trackSampleSet[0]
    for track in trackSampleSet:
            testTrackManager.insertTrack(track)
    insertedTrack.name = "Updated Track Name"
    insertedTrack.description = "Updated Track Description"
    testTrackManager.updateTrack(insertedTrack)
    fetchedTrack = testTrackManager.getTrack(insertedTrack.id)

    # ASSERT
    assert insertedTrack.toTuple() == fetchedTrack.toTuple()

def testDeleteTrack(testTrackManager, trackSampleSet):

    # ACT
    insertedTrack = trackSampleSet[0]
    for track in trackSampleSet:
        testTrackManager.insertTrack(track)
    testTrackManager.deleteTrack(insertedTrack.id)
    fetchedTrack = testTrackManager.getTrack(insertedTrack.id)
    fetchedTracks = testTrackManager.getTracks()

    # ASSERT
    assert len(fetchedTracks) == len(trackSampleSet) - 1
    assert fetchedTrack is None