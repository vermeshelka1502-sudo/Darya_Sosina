# Импорт настроек из модуля configuration, который содержит параметры конфигурации, такие как URL сервиса
import configuration

# Импорт библиотеки requests для выполнения HTTP-запросов
import requests

# Импорт данных запроса из модуля data, в котором определены заголовки и тело запроса
import data

def post_new_order(body):
    #Создаёт заказ и возвращает ответ API.
    return requests.post(configuration.URL_SERVICE + configuration.CREATE_ORDER,
                         json=body)


def get_order_by_track(track):
    #Получает заказ по треку и возвращает ответ API.
    return requests.get(configuration.URL_SERVICE + configuration.GET_ORDER_BY_TRACK, params={"t": track})