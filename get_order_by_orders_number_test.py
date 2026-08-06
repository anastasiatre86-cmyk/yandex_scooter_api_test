import sender_stand_request # импорт данных из модуля sender_stand_request
import data

def test_success_get_order():
    order = sender_stand_request.create_new_order(data.new_order)
    response = sender_stand_request.get_order(order)
    assert response.status_code == 200
    
    #Разина_Анастасия 45-я когорта - Финальный проект. Инженер по тестированию +