import data
import sender_stand_request


def test_create_order_and_get_order_by_track():
    # 1. Создаём заказ
    create_order_response = sender_stand_request.post_new_order(data.order_body)
    assert create_order_response.status_code == 201

    # 2. Сохраняем трек-номер созданного заказа
    track = create_order_response.json()["track"]

    # 3. Получаем заказ по трек-номеру
    get_order_response = sender_stand_request.get_order_by_track(track)

    # 4. Проверяем, что заказ успешно найден
    assert get_order_response.status_code == 200
    assert get_order_response.json()["order"]["track"] == track
