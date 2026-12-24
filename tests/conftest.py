import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.config import sett
from app.utils import hash
from app.database import get_db, Base
from app.oauth import create_access_token
from app import models

# ====================== Overide default database to a test_database ====================== #
SQLALCHEMY_DATABASE_URL = "".join([
    "postgresql+psycopg2://",
    sett.db_user,
    ":",
    sett.db_pass,
    "@",
    sett.db_host,
    ":",
    sett.db_port,
    "/",
    sett.db_name
])
engine = create_engine(SQLALCHEMY_DATABASE_URL)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base.metadata.create_all(bind=engine)
# ====================== Overide default database to a test_database ====================== #

@pytest.fixture
def session():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture
def client(session):
    def override_get_db():
        try:
            yield session
        finally:
            session.close()
    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)

# ====================== Create user at this point only be possible as superuser ====================== #
@pytest.fixture
def test_user_adm(session):
    new_adm_user = models.User(
        email=sett.admu,
        password=hash(sett.admp)
    )
    session.add(new_adm_user)
    session.commit()
    return new_adm_user.id

@pytest.fixture
def token_adm(test_user_adm):
    return create_access_token(
        {
            "user_id": str(test_user_adm)
        }
    )

@pytest.fixture
def authorized_client_adm(token_adm):
    return TestClient(
        app,
        headers={"Authorization": f"Bearer {token_adm}"}
    )

# ====================== Create user at this point only be possible as superuser ====================== #
@pytest.fixture
def test_user(authorized_client_adm):
    user_data = {
        'email': 'joe@hotmail.com',
        'password': 'secret123'
    }
    res = authorized_client_adm.post("/users/", json=user_data)
    assert res.status_code == 201
    new_user = res.json()
    new_user['password'] = user_data['password']
    return new_user

@pytest.fixture
def test_user2(authorized_client_adm):
    user_data = {
        'email': 'mark@hotmail.com',
        'password': 'secret123'
    }
    res = authorized_client_adm.post("/users/", json=user_data)
    assert res.status_code == 201
    new_user = res.json()
    new_user['password'] = user_data['password']
    return new_user

@pytest.fixture
def token(test_user):
    return create_access_token(
        {
            "user_id": str(test_user['id'])
        }
    )

@pytest.fixture
def authorized_client(client, token):
    client.headers = {
        **client.headers,
        "Authorization": f"Bearer {token}"
    }

    return client

@pytest.fixture
def test_posts(test_user, test_user2, session):
    post_data = [
        {
            'title': 'first title',
            'content': 'first content',
            'owner_id': test_user['id']
        },
        {
            'title': '2nd title',
            'content': '2nd content',
            'owner_id': test_user['id']
        },
        {
            'title': '3nd title',
            'content': '3nd content',
            'owner_id': test_user['id']
        },
        {
            'title': 'user2 title',
            'content': 'user2 content',
            'owner_id': test_user2['id']
        },
    ]

    def create_post_model(post):
        return models.Post(**post)

    post_map = map(create_post_model, post_data)
    posts = list(post_map)

    session.add_all(posts)
    session.commit()
    posts = session.query(models.Post).all()
    return posts
