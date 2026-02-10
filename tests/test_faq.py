import pytest
import allure
from utils.test_data import FAQ_ANSWERS


@allure.feature("FAQ")
class TestFAQ:

    @pytest.mark.parametrize("number, expected", enumerate(FAQ_ANSWERS))
    def test_faq_answers(self, home_page, number, expected):
        home_page.open_faq_question(number)
        answer_text = home_page.get_faq_answer(number)

        assert answer_text == expected
