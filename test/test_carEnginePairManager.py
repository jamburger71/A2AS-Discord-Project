from pathlib import Path

import pytest
import sys
src_path = Path(__file__).resolve().parent.parent / 'src'
db_path = src_path / 'Database'
class_path = src_path / 'Classes'
sys.path.append(str(src_path))
sys.path.append(str(db_path))
sys.path.append(str(class_path))

from Database.databaseManager import DatabaseManager
from Database.carManager import CarManager
from Database.engineManager import EngineManager
from Database.carEnginePairManager import CarEnginePairManager
from Classes.car import Car
from Classes.engine import Engine


@pytest.fixture()
def testCarEnginePairManager():
    testDB = DatabaseManager("Test_DB")
    testCarManager = CarManager(testDB.databaseConnection)
    testCarManager.insertCar(Car((1, "Test1", "Description", "Test", 2000, "tst_class", 10, 800, 820, 2.5, 10, 1.07, 0.01, 10)))
    testCarManager.insertCar(Car((2, "Test2", "Description", "Test", 2000, "tst_class", 10, 800, 820, 2.5, 10, 1.07, 0.01, 10)))
    testCarManager.insertCar(Car((3, "Test3", "Description", "Test", 2000, "tst_class", 10, 800, 820, 2.5, 10, 1.07, 0.01, 10)))
    testCarManager.insertCar(Car((4, "Test4", "Description", "Test", 2000, "tst_class_2", 10, 800, 820, 2.5, 10, 1.07, 0.01, 10)))
    testCarManager.insertCar(Car((5, "Test5", "Description", "Test", 2000, "tst_class_2", 10, 800, 820, 2.5, 10, 1.07, 0.01, 10)))
    testCarManager.insertCar(Car((6, "Test6", "Description", "Test", 2000, "tst_class_3", 10, 800, 820, 2.5, 10, 1.07, 0.01, 10)))
    
    testEngineManager = EngineManager(testDB.databaseConnection)
    testEngineManager.insertEngine(Engine((1, "E1", "Ferrari", 2006, 600, 65, 2500000)))
    testEngineManager.insertEngine(Engine((2, "RB12", "Honda", 2005, 575, 80, 1400000)))
    testEngineManager.insertEngine(Engine((3, "F106V8", "Toyota", 2007, 750, 85, 3000000)))
    testEngineManager.insertEngine(Engine((4, "Engine", "Maker", 2010, 999, 100, 100)))
    testEngineManager.insertEngine(Engine((5, "EcoBoom", "Ford", 2010, 230, 5, 10000)))
    
    testCarEnginePairManager = CarEnginePairManager(testDB.databaseConnection)
    yield testCarEnginePairManager
    testDB.deleteDatabase()

def test_addPair(testCarEnginePairManager: CarEnginePairManager):

    # ACT
    testCarEnginePairManager.addPair(1, 3)
    retrievedPair = testCarEnginePairManager.getPair(1, 3)

    # ASSERT
    assert retrievedPair is not None
    assert retrievedPair[0] == 1
    assert retrievedPair[1] == 3

def test_removePair(testCarEnginePairManager: CarEnginePairManager):

    # ACT
    testCarEnginePairManager.addPair(1, 1)
    testCarEnginePairManager.deletePair(1, 1)
    retrievedPair = testCarEnginePairManager.getPair(1, 1)

    # ASSERT
    assert retrievedPair is None

def test_getEnginesByCar(testCarEnginePairManager: CarEnginePairManager):

    # ACT
    testCarEnginePairManager.addPair(1, 1)
    testCarEnginePairManager.addPair(1, 2)
    testCarEnginePairManager.addPair(2, 3)
    testCarEnginePairManager.addPair(3, 3)
    retrievedPairs = testCarEnginePairManager.getEnginesForCar(1)

    # ASSERT
    assert len(retrievedPairs) == 2
    assert any(pair.ID == 1 for pair in retrievedPairs)
    assert any(pair.ID == 2 for pair in retrievedPairs)

def test_getCarsByEngine(testCarEnginePairManager: CarEnginePairManager):

    # ACT
    testCarEnginePairManager.addPair(1, 1)
    testCarEnginePairManager.addPair(1, 2)
    testCarEnginePairManager.addPair(2, 3)
    testCarEnginePairManager.addPair(3, 3)
    retrievedPairs = testCarEnginePairManager.getCarsForEngine(3)

    # ASSERT
    assert len(retrievedPairs) == 2
    assert any(pair.ID == 2 for pair in retrievedPairs)
    assert any(pair.ID == 3 for pair in retrievedPairs)