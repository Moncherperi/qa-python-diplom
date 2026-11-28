import pytest
import allure
from helpers.assertions import(
    assert_success_payment, assert_declined_payment, assert_field_errors
)

from data.data import (
    APPROVED_CARD, DECLINED_CARD,
    VALID_MONTH, VALID_YEAR, VALID_OWNER, VALID_CVC,
    INVALID_CARDS, INVALID_MONTHS, INVALID_YEARS, INVALID_OWNERS, INVALID_CVCS
)

@allure.title("Позитивный тест: успешная покупка тура в кредит по одобренной карте")
def test_successful_credit_payment(payment_page):
    # Открываем форму оплаты в кредит
    payment_page.open_credit_form()
    # Заполняем поля валидными данными одобренной карты и нажимаем "Продолжить"
    payment_page.fill_form(APPROVED_CARD, VALID_MONTH, VALID_YEAR, VALID_OWNER, VALID_CVC)
    assert_success_payment(payment_page, 'credit_request_entity')

@allure.title("Негативный тест: отказ в кредите по отклоненной карте")
def test_declined_credit_payment(payment_page):
    # Открываем форму оплаты в кредит
    payment_page.open_credit_form()
    # Заполняем поля данными отклоненной карты и нажимаем "Продолжить"
    payment_page.fill_form(DECLINED_CARD, VALID_MONTH, VALID_YEAR, VALID_OWNER, VALID_CVC)
    assert_declined_payment(payment_page, 'credit_request_entity')

@allure.title("Негативный тест - покупка в кредит: отправка пустой формы - отображение ошибок валидации под полями")
def test_empty_credit_form(payment_page):
    # Открываем форму оплаты в кредит
    payment_page.open_credit_form()
    # Оставляем поля формы пустыми и нажимаем "Продолжить"
    payment_page.fill_form('', '', '', '', '')
    assert_field_errors(payment_page, 'credit_request_entity', expected_count=5)

@allure.title("Негативный тест - покупка в кредит: невалидный номер карты (менее 16 цифр, несуществующая карта, ввод букв и спецсимволов)")
@pytest.mark.parametrize("card_number", INVALID_CARDS)
def test_credit_invalid_card_number(payment_page, card_number):
    # Открываем форму оплаты в кредит
    payment_page.open_credit_form()
    # Заполняем номер карты невалидными данными, остальные поля корректны, и нажимаем "Продолжить"
    payment_page.fill_form(card_number, VALID_MONTH, VALID_YEAR, VALID_OWNER, VALID_CVC)
    assert_field_errors(payment_page, 'credit_request_entity')

@allure.title("Негативный тест - покупка в кредит: некорректный месяц (00, 13, ввод одной цифры)")
@pytest.mark.parametrize("month", INVALID_MONTHS)
def test_credit_invalid_month(payment_page, month):
    # Открываем форму оплаты в кредит
    payment_page.open_credit_form()
    # Заполняем месяц невалидными данными, остальные поля корректны, и нажимаем "Продолжить"
    payment_page.fill_form(APPROVED_CARD, month, VALID_YEAR, VALID_OWNER, VALID_CVC)
    assert_field_errors(payment_page, 'credit_request_entity')

@allure.title("Негативный тест - покупка в кредит: некорректный год (прошедший год, например 25; далекий будущий год, например 50; ввод одной цифры)")
@pytest.mark.parametrize("year", INVALID_YEARS)
def test_credit_invalid_year(payment_page, year):
    # Открываем форму оплаты в кредит
    payment_page.open_credit_form()
    # Заполняем год невалидными данными, остальные поля корректны, и нажимаем "Продолжить"
    payment_page.fill_form(APPROVED_CARD, VALID_MONTH, year, VALID_OWNER, VALID_CVC)
    assert_field_errors(payment_page, 'credit_request_entity')

@allure.title("Негативный тест - покупка в кредит: некорректное имя владельца (кириллица, цифры, спецсимволы, граничные значения: 1 символ и 250 символов)")
@pytest.mark.parametrize("owner", INVALID_OWNERS)
def test_credit_invalid_owner(payment_page, owner):
    # Открываем форму оплаты в кредит
    payment_page.open_credit_form()
    # Заполняем владельца невалидными данными, остальные поля корректны, и нажимаем "Продолжить"
    payment_page.fill_form(APPROVED_CARD, VALID_MONTH, VALID_YEAR, owner, VALID_CVC)
    assert_field_errors(payment_page, 'credit_request_entity')

@allure.title("Негативный тест - покупка в кредит: некорректный CVC/CVV (менее 3 цифр, ввод букв и спецсимволов)")
@pytest.mark.parametrize("cvc", INVALID_CVCS)
def test_credit_invalid_cvc(payment_page, cvc):
    # Открываем форму оплаты в кредит
    payment_page.open_credit_form()
    # Заполняем поле cvc невалидными данными, остальные поля корректны, и нажимаем "Продолжить"
    payment_page.fill_form(APPROVED_CARD, VALID_MONTH, VALID_YEAR, VALID_OWNER, cvc)
    assert_field_errors(payment_page, 'credit_request_entity')