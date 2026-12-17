def count_veg(list_veg, type):

    count = 0

    for veg in list_veg:
        
        if veg["type"] == type:
            count += veg["quantity"]
    
    
    return count





def test_one_root_type():
    assert count_veg([{"name": "Parsnip", "type": "root", "quantity": 4}], "root") == 4

def test_repeat_root_type():
    assert count_veg([{"name": "Parsnip", "type": "root", "quantity": 4}, 
                        {"name": "Carrot", "type": "root", "quantity": 5}], "root") == 9

def test_mixed_types():
    assert count_veg([{"name": "Parsnip", "type": "root", "quantity": 4}, 
                        {"name": "Carrot", "type": "root", "quantity": 5},
                            {"name": "Broccoli", "type": "brassica", "quantity": 1}], "root") == 9

def test_not_root_type():
    assert count_veg([{"name": "Parsnip", "type": "root", "quantity": 4}, 
                        {"name": "Carrot", "type": "root", "quantity": 5},
                            {"name": "Broccoli", "type": "brassica", "quantity": 1}], "brassica") == 1
