import allure
from helpers.db_helper import get_status


@allure.step("Проверить успешную оплату и статус APPROVED в БД")
def assert_success_payment(page, table_name):
    assert 'Операция одобрена Банком.' in page.get_success_notification_text()
    assert get_status(table_name) == 'APPROVED'


@allure.step("Проверить отказ банка и статус DECLINED в БД")
def assert_declined_payment(page, table_name):
    assert 'Ошибка! Банк отказал в проведении операции.' in page.get_error_notification_text()
    assert get_status(table_name) == 'DECLINED'


@allure.step("Проверить количество ошибок валидации ({expected_count}) и отсутствие записи в БД")
def assert_field_errors(page, table_name, expected_count=1):
    errors = page.get_field_errors()
    assert len(errors) == expected_count
    assert get_status(table_name) is None