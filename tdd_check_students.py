def check_students(list_students, cohort):
    
    for student in list_students:
        if student['cohort'] == cohort:
            return True
        else:
            return False


def test_one_month():
    assert check_students([{"name": "Ben", "cohort": "October"}], 'October') == True
def test_one_montht_not_exist():
    assert check_students([{"name": "Ben", "cohort": "October"}], 'May') == False
def test_multiple_months():
    assert check_students([{"name": "Ben", "cohort": "October"}, 
    {"name": "Ben", "cohort": "October"}, 
    {"name": "Amanda", "cohort": "April"},
    {"name": "Matt", "cohort": "April"}], 'April') == False
def test_multiple_months_wrong_cohort():
    assert check_students([{"name": "Ben", "cohort": "April"}, 
    {"name": "Ben", "cohort": "April"}, 
    {"name": "Amanda", "cohort": "April"},
    {"name": "Matt", "cohort": "April"}], 'April') == True