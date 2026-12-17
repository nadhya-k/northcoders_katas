import re

# A valid username:

# is at least 5 characters long
# may only contain lowercase letters, numbers and underscores
# is no longer than 20 characters



def check_usernames(usernames):

    for name in usernames:

        NAME_RULES = r'^[a-z0-9_]{5,20}$'

        name_rules_met = re.findall(NAME_RULES, name)

        confirmation = bool(name_rules_met)

        if confirmation == False:
            return False

    return True

        
        



    
    # if (len(name) > 4 and len(name) < 21):
    #     for name in usernames:
    #         if (name.islower() or name.isdigit() or name == "_"):
    #             continue
    #         else:
    #             return False
    #     return True
    # else:
    #     return False   



def test_character_length_one_username():
    assert check_usernames('sam1') == False

def test_character_length_two_usernames():
    assert check_usernames(['dave_92', 'samantha1']) == True

def test_character_length_two_usernames_one_fails():
    assert check_usernames(['dave_92', 'sam1']) == False

def test_character_uppercase():
    assert check_usernames(['Dave_92', 'sam1']) == False

def test_character_not_underscore():
    assert check_usernames(['dave_92', '?samantha1']) == False