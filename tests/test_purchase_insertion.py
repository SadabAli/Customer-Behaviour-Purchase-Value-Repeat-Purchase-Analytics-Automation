
"""
Purpose:
Tests the purchase database insertion function.

Uses mock database objects to test insertion
without changing the actual PostgreSQL database.
"""

from services import purchase_service


class MockCursor:

    def execute(self, query, values):
        self.query = query
        self.values = values

    def fetchone(self):
        return (1001,)

    def close(self):
        pass


class MockConnection:

    def __init__(self):
        self.cursor_object = MockCursor()
        self.committed = False
        self.rolled_back = False
        self.closed = False

    def cursor(self):
        return self.cursor_object

    def commit(self):
        self.committed = True

    def rollback(self):
        self.rolled_back = True

    def close(self):
        self.closed = True


def test_successful_purchase_insertion(monkeypatch):

    mock_connection = MockConnection()

    monkeypatch.setattr(
        purchase_service,
        "get_connection",
        lambda: mock_connection
    )

    data = {
        "Order Date": "2026-12-20",
        "Purchase Price Per Unit": "500.00",
        "Quantity": "2",
        "Survey ResponseID": "USER1001",
        "Purchase Value": "1000.00"
    }

    result = purchase_service.insert_purchase(data)

    assert result["success"] is True
    assert result["record_id"] == 1001
    assert mock_connection.committed is True
    assert mock_connection.closed is True

    assert mock_connection.cursor_object.values[-1] == "UI_ENTRY"


def test_invalid_purchase_not_inserted(monkeypatch):

    def database_should_not_connect():
        raise AssertionError("Database should not be called")

    monkeypatch.setattr(
        purchase_service,
        "get_connection",
        database_should_not_connect
    )

    data = {
        "Order Date": "2026-12-20",
        "Purchase Price Per Unit": "500.00",
        "Quantity": "0",
        "Survey ResponseID": "USER1001",
        "Purchase Value": "0.00"
    }

    result = purchase_service.insert_purchase(data)

    assert result["success"] is False
    assert len(result["errors"]) > 0
