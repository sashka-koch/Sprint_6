import pytest
import allure
from utils.test_data import FAQ_ANSWERS


@allure.feature("FAQ")
@pytest.mark.parametrize("number, expected", enumerate(FAQ_ANSWERS))
def test_faq_answers(home_page, number, expected):
    home_page.open_faq_question(number)
    assert home_page.get_faq_answer(number) == expected
