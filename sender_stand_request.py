import requests

import configuration
import data


def post_new_order(order_body):
    """Создаёт заказ и возвращает ответ API."""
    return requests.post(
        configuration.URL_SERVICE + configuration.CREATE_ORDER_PATH,
        json=order_body,
        headers=data.headers
    )


def get_order_by_track(track):
    """Возвращает ответ API с данными заказа по трек-номеру."""
    return requests.get(
        configuration.URL_SERVICE + configuration.GET_ORDER_BY_TRACK_PATH,
        params={"t": track}
    )
