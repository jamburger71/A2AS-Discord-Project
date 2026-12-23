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
from Database.driverContractManager import DriverContractManager
from Classes.contract import Contract

@pytest.fixture()
def testDCManager():
    testDB = DatabaseManager("Test_DB")
    testmanager = DriverContractManager(testDB.databaseConnection)
    yield testmanager
    testDB.deleteDatabase()