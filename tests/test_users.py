import pytest
from jose import jwt
from app import schemas
from app.config import sett

# ====================== PYtest ====================== #
# run on root project always
# pytest --disable-warnings -xsv tests/test_users.py

def test_root(client):
    res = client.get("/")
    assert res.json().get('message') == 'Welcome to my api'
    assert res.status_code == 200

def test_create_user_whitout_login(client):
    res = client.post("/users/", json={
        'email': 'joe@hotmail.com',
        'password': 'secret123'
    })
    assert res.status_code == 401

def test_create_user_adm_login(authorized_client_adm):
    res = authorized_client_adm.post("/users/", json={
        'email': 'joe@hotmail.com',
        'password': 'secret123'
    })
    assert res.status_code == 201

def test_login_user(client, test_user):
    res = client.post(
        '/login',
        data={
            'username': test_user['email'],
            'password': test_user['password']
        })
    login_res = schemas.Token(**res.json())
    payload = jwt.decode(login_res.access_token, sett.skey, algorithms=[sett.algo])
    id = payload.get('user_id')
    assert id == test_user['id']
    assert login_res.token_type == 'bearer'
    assert res.status_code == 200

@pytest.mark.parametrize("email, password, status_code",[
    ('wrongemail@hotmail.com', 'secret123', 403),
    ('joe@hotmail.com', 'wrongpassword', 403),
    ('wrongemail@hotmail.com', 'wrongpassword', 403),
    (None, 'secret123', 422),
    ('joe@hotmail.com', None, 422)
])
def test_incorrect_login(client, email, password, status_code):
    res = client.post(
        '/login',
        data={
            'username': email,
            'password': password
        })
    assert res.status_code == status_code