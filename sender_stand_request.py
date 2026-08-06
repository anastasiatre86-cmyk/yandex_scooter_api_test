import configuration # импорт настроек из модуля configuration
import requests # импорт библиотеки requests
import data # импорт данных из модуля data

def create_new_order(body): #функция для создания нового заказа
    body = data.new_order
    response = requests.post(configuration.URL_SERVISE + configuration.CREATE_ORDER, json=body, headers=data.headers) #отправить post-запос для создания пользователя
    return response.json()["track"]  #возвращаем номер трека заказа

def get_order(order):
    response = requests.get(configuration.URL_SERVISE + configuration.GET_ORDER + "?t=" + str(order))
    return response