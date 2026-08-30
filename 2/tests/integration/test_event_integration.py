import pytest
from src.event import Event
from src.member_service import MemberService


@pytest.fixture
def member_service_integration():
    return MemberService()


@pytest.fixture
def event_integration(member_service_integration):
    return Event(member_service_integration)


@pytest.mark.integration
def test_register_new_member(event_integration, member_service_integration, mocker):

    # Arrange
    member = "Robin"

    # Act
    event_integration.register_new_member(member)

    # Assert
    assert member in member_service_integration.members
    assert member in event_integration.registered_members