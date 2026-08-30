import pytest
from src.event import Event

#Fixtur för test av sign_up.
@pytest.fixture
def event():
    return Event(None)

@pytest.mark.unit
def test_sign_up(event):
    # Arrange
    member = "Robin"

    # Act
    event.sign_up(member)

    # Assert
    assert member in event.registered_members
