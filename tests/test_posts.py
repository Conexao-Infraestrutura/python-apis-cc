import pytest
from app import schemas

def test_get_all_posts(authorized_client, test_posts):
    res = authorized_client.get(
        '/posts/'
    )
    
    assert len(res.json()) == len(test_posts)
    assert res.status_code == 200

def test_unauthorized_user_get_all_posts(client):
    res = client.get(
        '/posts/'
    )
    assert res.status_code == 401

def test_unauthorized_user_get_one_posts(client, test_posts):
    res = client.get(
        f"/posts/{test_posts[0].id}"
    )
    assert res.status_code == 401

def test_get_one_post_not_exists(authorized_client):
    res = authorized_client.get(
        '/posts/8888'
    )
    assert res.status_code == 404

def test_get_one_post(authorized_client, test_posts):
    res = authorized_client.get(
        f"/posts/{test_posts[0].id}"
    )
    post = schemas.PostOut(**res.json())

    assert post.Post.id == test_posts[0].id
    assert post.Post.content == test_posts[0].content
    assert post.Post.title == test_posts[0].title
    assert res.status_code == 200

@pytest.mark.parametrize("title, content, published",[
    ("some title", "some content", True),
    ("fav pizza", "love cheese", False),
    ("some build", "some construction", True),
])
def test_create_post(authorized_client, test_user, title, content, published):
    res = authorized_client.post(
        '/posts/',
        json={
            'title': title,
            'content': content,
            'published': published,
        })
    created_post = schemas.Post(**res.json())
    assert res.status_code == 201
    assert created_post.title == title
    assert created_post.content == content
    assert created_post.published == published
    assert created_post.owner_id == test_user['id']

def test_create_post_default_published_true(authorized_client, test_user):
    res = authorized_client.post(
        '/posts/',
        json={
            'title': 'arbitrary title',
            'content': 'content'
        })
    created_post = schemas.Post(**res.json())
    assert res.status_code == 201
    assert created_post.title == 'arbitrary title'
    assert created_post.content == 'content'
    assert created_post.published == True
    assert created_post.owner_id == test_user['id']

def test_unauthorized_user_create_post(client):
    res = client.post(
        '/posts/',
        json={
            'title': 'arbitrary title',
            'content': 'content'
        })
    assert res.status_code == 401

def test_unauthorized_user_delete_post(client, test_posts):
    res = client.delete(
        f"/posts/{test_posts[0].id}"
    )
    assert res.status_code == 401

def test_authorized_user_delete_post(authorized_client, test_posts):
    res = authorized_client.delete(
        f"/posts/{test_posts[0].id}"
    )
    assert res.status_code == 204

def test_authorized_user_delete_non_exists_post(authorized_client):
    res = authorized_client.delete(
        f"/posts/12345678980"
    )
    assert res.status_code == 404

def test_authorized_user_delete_other_user_post(authorized_client, test_posts):
    res = authorized_client.delete(
        f"/posts/{test_posts[3].id}"
    )
    assert res.status_code == 403

def test_authorized_user_update_post(authorized_client, test_posts):
    data = {
        "title": "update title",
        "content": "update content",
        "id": test_posts[0].id
    }
    res = authorized_client.put(
        f"/posts/{test_posts[0].id}",
        json=data
    )
    update_posts = schemas.Post(**res.json())
    assert res.status_code == 200
    assert update_posts.title == data['title']
    assert update_posts.content == data['content']

def test_authorized_user_update_other_user_post(authorized_client, test_user, test_user2, test_posts):
    data = {
        "title": "update title",
        "content": "update content",
        "id": test_posts[3].id
    }
    res = authorized_client.put(
        f"/posts/{test_posts[3].id}",
        json=data
    )
    assert res.status_code == 403

def test_unauthorized_user_update_post(client, test_posts):
    res = client.put(
        f"/posts/{test_posts[0].id}"
    )
    assert res.status_code == 401

def test_authorized_user_update_non_exists_post(authorized_client, test_posts):
    data = {
        "title": "update title",
        "content": "update content",
        "id": test_posts[3].id
    }
    res = authorized_client.put(
        f"/posts/12345678980",
        json=data
    )
    assert res.status_code == 404