import sender_stand_request
import data



def possitive_test (name):
    user = sender_stand_request.create_user()
    assert user.status_code == 201
    assert user.json()['authToken'] is not None

    token = user.json()['authToken']
    kit = sender_stand_request.create_kit(token, name)
    assert kit.status_code == 201
    assert kit.json()['name'] == name

def negative_test (name):
    user = sender_stand_request.create_user()
    assert user.status_code == 201
    assert user.json()['authToken'] is not None

    token = user.json()['authToken']
    kit = sender_stand_request.create_kit(token, name)
    assert kit.status_code == 400

def test_1_create_kit_one_character():
    possitive_test(data.test1_one_character)

def test_2_create_kit_511_characters():
    possitive_test(data.test2_511_characters)

def test_3_create_kit_0_characters():
    possitive_test(data.test3_0_characters)

def test_4_create_kit_512_characters():
    possitive_test(data.test4_512_characters)

def test_5_create_kit_special_characters():
    possitive_test(data.test_5_Special_characters)

def test_6_create_kit_with_spaces():
    possitive_test(data.test_6_with_spaces)

def test_7_create_kit_with_numbers():
    possitive_test(data.test_7_with_numbers)

def test_8_create_kit_without_parameter():
    possitive_test(data.test_8_without_parameter)

def test_9_create_kit_with_another_type_of_parameter():
    possitive_test(data.test_9_another_type_of_parameter)



