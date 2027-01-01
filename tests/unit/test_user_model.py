from app.models.enums import UserRole
from app.models.user import User


def test_user_model_table_name():
    assert User.__tablename__ == "users"


def test_user_model_has_uuid_primary_key():
    column = User.__table__.c.id

    assert column.primary_key is True


def test_user_model_role_configuration():
    column = User.__table__.c.role

    assert column.type.enums == [
        "passenger",
        "inspector",
        "admin",
    ]
