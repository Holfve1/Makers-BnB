from lib.user import User

def test_user_initialises():
    user = User(1, 'Dave', 'StellaArtois1!', 'dave@dave.com', 447123456789)
    assert user.id == 1
    assert user.username == 'Dave'
    assert user.password == 'StellaArtois1!'
    assert user.email == 'dave@dave.com'
    assert user.phone_number == 447123456789

def test_users_are_equal():
    user1 = User(1, 'Dave', 'StellaArtois1!', 'dave@dave.com', 447123456789)
    user2 = User(1, 'Dave', 'StellaArtois1!', 'dave@dave.com', 447123456789)
    assert user1 == user2

def test_users_formatted():
    user = User(1, 'Dave', 'StellaArtois1!', 'dave@dave.com', 447123456789)
    assert str(user) == "User(1, 'Dave', 'StellaArtois1!', 'dave@dave.com', 447123456789)"