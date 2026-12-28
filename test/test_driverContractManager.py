from pathlib import Path
import random
import pytest
import sys

src_path = Path(__file__).resolve().parent.parent / 'src'
db_path = src_path / 'Database'
class_path = src_path / 'Classes'
sys.path.append(str(src_path))
sys.path.append(str(db_path))
sys.path.append(str(class_path))

from Database.databaseManager import DatabaseManager
from Database.teamManager import TeamManager
from Database.driverManager import DriverManager
from Database.driverContractManager import DriverContractManager
from Classes.team import Team
from Classes.driver import Driver
from Classes.contract import Contract


@pytest.fixture()
def testDCManager():
    testDB = DatabaseManager("Test_DB")
    testmanager = DriverContractManager(testDB.databaseConnection)
    testDriverManager = DriverManager(testDB.databaseConnection)
    for i in range(12):
        testDriverManager.insertDriver(Driver.randomDriver(i))
    testTeamManager = TeamManager(testDB.databaseConnection)
    for i in range(7):
        testTeamManager.insertTeam(Team.randomTeam(i))
    yield testmanager
    testDB.deleteDatabase()


@pytest.fixture()
def sampleSet():

    set = []
    set.append(Contract((0, 0, 0, 1, 10, 10, True)))
    set.append(Contract((1, 1, 0, 2, 10, 10, True)))
    set.append(Contract((2, 2, 1, 1, 10, 10, True)))
    set.append(Contract((3, 3, 1, 2, 10, 10, True)))
    set.append(Contract((4, 4, 2, 1, 10, 10, True)))
    set.append(Contract((5, 5, 2, 2, 10, 10, True)))
    set.append(Contract((6, 6, 3, 1, 10, 10, True)))
    set.append(Contract((7, 7, 3, 2, 10, 10, True)))
    set.append(Contract((8, 8, 4, 1, 10, 9, True)))
    set.append(Contract((9, 9, 4, 2, 10, 1, True)))
    set.append(Contract((10, 0, 3, 1, 10, 10, False)))
    set.append(Contract((11, 1, 2, 2, 10, 10, False)))
    set.append(Contract((12, 2, 4, 1, 10, 10, False)))
    set.append(Contract((13, 3, 0, 2, 10, 10, False)))
    set.append(Contract((14, 4, 1, 2, 10, 10, False)))
    set.append(Contract((15, 5, 0, 2, 10, 10, False)))
    set.append(Contract((16, 6, 4, 1, 10, 10, False)))
    set.append(Contract((17, 7, 3, 2, 10, 10, False)))
    set.append(Contract((18, 8, 1, 1, 10, 10, False)))
    set.append(Contract((19, 9, 2, 1, 10, 10, False)))
    return set


def testAddAndGetContract(testDCManager, sampleSet):

    # ACT
    for contract in sampleSet:
        testDCManager.insertContract(contract)
    fetchedContract = testDCManager.getContract(8)
    # ASSERT
    assert fetchedContract.toTuple() == sampleSet[8].toTuple()
    assert fetchedContract.ID == 8
    assert fetchedContract.driverID == 8
    assert fetchedContract.teamID == 4
    assert fetchedContract.slot == 1
    assert fetchedContract.length == 10
    assert fetchedContract.remaining == 9
    assert fetchedContract.active


def testGetActiveContractForTeam(testDCManager, sampleSet):

    # ACT
    for contract in sampleSet:
        testDCManager.insertContract(contract)
    fetchedContract = testDCManager.getActiveTeamContract(2, 1)
    # ASSERT
    assert fetchedContract.toTuple() == sampleSet[4].toTuple()


def testGetActiveContractForTeamWhenNotExists(testDCManager, sampleSet):

    # ACT
    for contract in sampleSet:
        testDCManager.insertContract(contract)
    fakeContract = testDCManager.getActiveTeamContract(6, 1)
    # ASSERT
    assert fakeContract is None

def testGetActiveContractsForTeam(testDCManager, sampleSet):

    # ACT
    for contract in sampleSet:
        testDCManager.insertContract(contract)
    teamContracts = testDCManager.getActiveTeamContracts(3)
    # ASSERT
    assert len(teamContracts) == 2
    for contract in teamContracts:
        assert contract.teamID == 3
        assert contract.active


def testGetAllContractsForTeam(testDCManager, sampleSet):

    # ACT
    for contract in sampleSet:
        testDCManager.insertContract(contract)
    teamContracts = testDCManager.getAllTeamContracts(1)
    # ASSERT
    assert len(teamContracts) == 4
    for contract in teamContracts:
        assert contract.teamID == 1


def testGetActiveContractForDriver(testDCManager, sampleSet):

    # ACT
    for contract in sampleSet:
        testDCManager.insertContract(contract)
    driverContract = testDCManager.getActiveDriverContract(6)
    # ASSERT
    assert driverContract.toTuple() == sampleSet[6].toTuple()


def testGetActiveContractForDriverWhenNotExists(testDCManager, sampleSet):

    # ACT
    for contract in sampleSet:
        testDCManager.insertContract(contract)
    fakeContract = testDCManager.getActiveDriverContract(11)
    # ASSERT
    assert fakeContract is None


def testGetAllContractsForDriver(testDCManager, sampleSet):

    # ACT
    for contract in sampleSet:
        testDCManager.insertContract(contract)
    driverContracts = testDCManager.getAllDriverContracts(7)
    # ASSERT
    assert len(driverContracts) == 2
    for contract in driverContracts:
        assert contract.driverID == 7


def testGetActiveContracts(testDCManager, sampleSet):

    # ACT
    for contract in sampleSet:
        testDCManager.insertContract(contract)
    activeContracts = testDCManager.getActiveContracts()
    # ASSERT
    assert len(activeContracts) == 10
    for contract in activeContracts:
        assert contract.active


def testGetAllContracts(testDCManager, sampleSet):

    # ACT
    for contract in sampleSet:
        testDCManager.insertContract(contract)
    allContracts = testDCManager.getAllContracts()
    # ASSERT
    assert len(allContracts) == 20


def testEditContract(testDCManager, sampleSet):

    # ACT
    for contract in sampleSet:
        testDCManager.insertContract(contract)
    modifiedContract: Contract = testDCManager.getContract(8)
    modifiedContract.remaining = 2
    modifiedContract.length = 4
    modifiedContract.active = False
    testDCManager.editContract(modifiedContract)
    fetchedContract = testDCManager.getContract(8)
    # ASSERT
    assert modifiedContract.toTuple() == fetchedContract.toTuple()
    assert fetchedContract.length == modifiedContract.length
    assert fetchedContract.remaining == modifiedContract.remaining
    assert not fetchedContract.active


def testMatureAllContracts(testDCManager, sampleSet):

    # ACT
    for contract in sampleSet:
        testDCManager.insertContract(contract)
    expiredContracts = testDCManager.matureAllActiveContracts()
    allContracts = testDCManager.getContracts()
    # ASSERT
    assert len(expiredContracts) == 1
    for index, contract in enumerate(allContracts):
        if contract.ID == 9:
            assert not contract.active
        if contract.active:
            assert contract.remaining == sampleSet[index].remaining - 1
        assert contract.remaining >= 0


def testEndContract(testDCManager, sampleSet):

    # ACT
    for contract in sampleSet:
        testDCManager.insertContract(contract)
    contractToEnd = sampleSet[3]
    testDCManager.endContract(contractToEnd.ID)
    endedContract = testDCManager.getContract(contractToEnd.ID)
    # ASSERT
    assert not endedContract.active
    assert contractToEnd.active


def testExtendContract(testDCManager, sampleSet):

    # ACT
    for contract in sampleSet:
        testDCManager.insertContract(contract)
    contractToExtend = sampleSet[1]
    testDCManager.extendContract(contractToExtend.ID, 5)
    extendedContract = testDCManager.getContract(contractToExtend.ID)
    # ASSERT
    assert extendedContract.ID == contractToExtend.ID
    assert extendedContract.length == contractToExtend.length + 5
    assert extendedContract.remaining == contractToExtend.remaining + 5


def testDeleteContract(testDCManager, sampleSet):

    # ACT
    for contract in sampleSet:
        testDCManager.insertContract(contract)
    contractToDelete = sampleSet[random.randint(0, 19)]
    testDCManager.deleteContract(contractToDelete.ID)
    deletedContract = testDCManager.getContract(contractToDelete.ID)
    allContracts = testDCManager.getAllContracts()
    # ASSERT
    assert len(allContracts) == len(sampleSet) - 1
    assert deletedContract is None
