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
def testCarClassManager():
    testDB = DatabaseManager("Test_DB")
    testcarclassmanager = CarClassManager(testDB.databaseConnection)
    yield testcarclassmanager
    testDB.deleteDatabase()

@pytest.fixture()
