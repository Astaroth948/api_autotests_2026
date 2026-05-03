from pydantic import BaseModel, ConfigDict, EmailStr, Field

from testdata.fields.alias import FieldsAlias
from testdata.fields.length import FieldsLength
from tools.fakers import fake


class CreateUserRequestSchema(BaseModel):
    """
    Описание структуры запроса на создание пользователя.
    """

    model_config = ConfigDict(populate_by_name=True)

    email: EmailStr = Field(
        default_factory=fake.email, min_length=FieldsLength.MIN_EMAIL, max_length=FieldsLength.MAX_EMAIL
    )
    password: str = Field(
        default_factory=fake.password, min_length=FieldsLength.MIN_PASSWORD, max_length=FieldsLength.MAX_PASSWORD
    )
    last_name: str = Field(
        alias=FieldsAlias.LAST_NAME,
        default_factory=fake.last_name,
        min_length=FieldsLength.MIN_LAST_NAME,
        max_length=FieldsLength.MAX_LAST_NAME,
    )
    first_name: str = Field(
        alias=FieldsAlias.FIRST_NAME,
        default_factory=fake.first_name,
        min_length=FieldsLength.MIN_FIRST_NAME,
        max_length=FieldsLength.MAX_FIRST_NAME,
    )
    middle_name: str = Field(
        alias=FieldsAlias.MIDDLE_NAME,
        default_factory=fake.middle_name,
        min_length=FieldsLength.MIN_MIDDLE_NAME,
        max_length=FieldsLength.MAX_MIDDLE_NAME,
    )


class IncorrectCreateUserRequestSchema(CreateUserRequestSchema):
    """
    Описание структуры запроса на создание пользователя с некорректными данными.
    """

    model_config = ConfigDict(populate_by_name=True)

    email: str = Field(default_factory=fake.email)
    password: str = Field(default_factory=fake.password)
    last_name: str = Field(alias=FieldsAlias.LAST_NAME, default_factory=fake.last_name)
    first_name: str = Field(alias=FieldsAlias.FIRST_NAME, default_factory=fake.first_name)
    middle_name: str = Field(alias=FieldsAlias.MIDDLE_NAME, default_factory=fake.middle_name)


class UpdateUserRequestSchema(BaseModel):
    """
    Описание структуры запроса на обновление пользователя.
    """

    model_config = ConfigDict(populate_by_name=True)

    email: EmailStr | None = Field(
        default_factory=fake.email, min_length=FieldsLength.MIN_EMAIL, max_length=FieldsLength.MAX_EMAIL
    )
    last_name: str | None = Field(
        alias=FieldsAlias.LAST_NAME,
        default_factory=fake.last_name,
        min_length=FieldsLength.MIN_LAST_NAME,
        max_length=FieldsLength.MAX_LAST_NAME,
    )
    first_name: str | None = Field(
        alias=FieldsAlias.FIRST_NAME,
        default_factory=fake.first_name,
        min_length=FieldsLength.MIN_FIRST_NAME,
        max_length=FieldsLength.MAX_FIRST_NAME,
    )
    middle_name: str | None = Field(
        alias=FieldsAlias.MIDDLE_NAME,
        default_factory=fake.middle_name,
        min_length=FieldsLength.MIN_MIDDLE_NAME,
        max_length=FieldsLength.MAX_MIDDLE_NAME,
    )


class IncorrectUpdateUserRequestSchema(UpdateUserRequestSchema):
    """
    Описание структуры запроса на обновление пользователя с некорректными данными.
    """

    model_config = ConfigDict(populate_by_name=True)

    email: str | None = Field(default_factory=fake.email)
    last_name: str | None = Field(alias=FieldsAlias.LAST_NAME, default_factory=fake.last_name)
    first_name: str | None = Field(alias=FieldsAlias.FIRST_NAME, default_factory=fake.first_name)
    middle_name: str | None = Field(alias=FieldsAlias.MIDDLE_NAME, default_factory=fake.middle_name)
