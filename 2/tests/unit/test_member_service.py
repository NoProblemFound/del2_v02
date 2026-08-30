import pytest
from src.member_service import MemberService

@pytest.fixture
def member_service():
    return MemberService()

@pytest.mark.unit
def test_add_member(member_service, mocker):
    # Arrange
    # Fixture retunerar ett objekt som heter member_service
    member = "Robin"
    # Övervaka metoden add_member på det här objektet och notera om den anropas."
    spy = mocker.spy(member_service, "add_member")

    # Act Anropar add_member i MemberService klassen
    member_service.add_member(member)

    # Assert - spion kollar om add_member anropades med Robin som in parameter
    spy.assert_called_once_with(member)
    assert member in member_service.members