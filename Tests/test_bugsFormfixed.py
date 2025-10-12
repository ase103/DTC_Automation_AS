import pytest
import re
from playwright.sync_api import Page, expect
from pages.BugsFormPageUpdated import BugsFormPage


@pytest.fixture
def bugsForm_page(page:Page, base_url: str):
    nav = BugsFormPage(page, base_url)
    nav.navigate()
    return nav


# -------------------------------------------------------------Test Cases - Mandatory Fields-------------------------------------------------------------------
# TC001: Last Name Mandatory field validation
def test_last_name_mandatory_field_validation(bugsForm_page: BugsFormPage):
    # Leave last name empty and try to submit with other mandatory fields valid
    bugsForm_page.fill_form_data_fields("Amali", "", "1234567890", "Amali.Sen@example.com", "New Zealand", "12qw#@ab")
    bugsForm_page.registration_button.click()
    
    # If last name is empty, success message is NOT visible (form should fail)
    if (bugsForm_page.last_name.input_value()) is "":
        print("Last Name is empty")
        expect(bugsForm_page.success_message).not_to_be_visible()

# TC002: Phone Number Field is Mandatory
def test_phone_number_field_is_mandatory(bugsForm_page: BugsFormPage):
    # Leave phone number empty and try to submit with other mandatory fields valid
    bugsForm_page.fill_form_data_fields("Amali","Sen","", "Amali.Sen@example.com", "New Zealand", "12qw#@ab")
    bugsForm_page.registration_button.click()
     # If Phone number is empty, success message is NOT visible and phone error message is visible (form should fail)
    if (bugsForm_page.phone_number.input_value()) is "":
        print("Phone Number is empty")
        expect(bugsForm_page.success_message).not_to_be_visible()
        expect(bugsForm_page.phone_number_error).to_be_visible()
    
# TC003: Email Address Field is Mandatory
def test_email_address_field_is_mandatory(bugsForm_page: BugsFormPage):
    # Leave email address empty and try to submit with other mandatory fields valid
    bugsForm_page.fill_form_data_fields("Amali", "Sen", "1234567890", "","New Zealand", "12qw#@ab")
    bugsForm_page.registration_button.click()
    # If Email address is empty, success message is NOT visible (form should fail)
    if (bugsForm_page.email_address.input_value()) is "":
        print("Email Address is empty")
        expect(bugsForm_page.success_message).not_to_be_visible()
    
# TC004: Password Field is Mandatory
def test_password_field_is_mandatory(bugsForm_page: BugsFormPage):
    # Leave password empty and try to submit with other mandatory fields valid
    bugsForm_page.fill_form_data_fields("Amali", "Sen", "1234567890", "Amali.Sen@example.com", "New Zealand", "")
    bugsForm_page.registration_button.click()
     # If Email Password is empty, success message is NOT visible and error message is visible (form should fail)
    if (bugsForm_page.password.input_value()) is "":
        expect(bugsForm_page.password_error).to_be_visible()
        expect(bugsForm_page.success_message).not_to_be_visible()

# -------------------------------------------------------------Test Cases - Phone Number Field Validation-------------------------------------------------------------------

# TC005: Phone Number Label text validation
def test_phone_number_label_text_validation(bugsForm_page: BugsFormPage):
    label_text = bugsForm_page.phone_number_label.text_content()
    assert "Phone number*" in label_text
    
# TC006-Positive: Phone Number field to accept only numbers : Positive scenario
def test_phone_number_field_to_accept_only_numbers(bugsForm_page: BugsFormPage):
    bugsForm_page.phone_number.fill("1234567890")
    val1 = bugsForm_page.phone_number.input_value()
    assert val1.isdigit()
    # Try to submit the form
    bugsForm_page.fill_form_data_fields("Amali", "Sen", val1,"Amali.Sen@example.com", "New Zealand", "12qw#@ab")
    bugsForm_page.registration_button.click()
    expect(bugsForm_page.phone_number_error).not_to_be_visible()
    expect(bugsForm_page.success_message).to_be_visible    
    
# TC006-Negative: Phone Number field to accept only numbers : Negative scenario
def test_phone_number_field_to_accept_only_numbers_negative(bugsForm_page: BugsFormPage):
    bugsForm_page.phone_number.fill("12345jjkklnny")
    val2 = bugsForm_page.phone_number.input_value()
    assert not val2.isdigit()
    
    # Try to submit the form
    bugsForm_page.fill_form_data_fields("Amali", "Sen", val2,"Amali.Sen@example.com", "New Zealand", "12qw#@ab")
    bugsForm_page.registration_button.click()
    expect(bugsForm_page.phone_number_error).to_be_visible() # phone number is not only digits 
    expect(bugsForm_page.phone_number_error).to_contain_text("The phone number should")
    expect(bugsForm_page.success_message).not_to_be_visible # user not created


# TC007-Positive: Phone Number length validation : Positive scenario
def test_phone_number_length_validation(bugsForm_page: BugsFormPage):
    bugsForm_page.phone_number.fill("01234567899") # Valid length 10 or more
    val3 = bugsForm_page.phone_number.input_value()
    assert bugsForm_page.phone_number_length(val3) is True
    
    # Try to submit the form
    bugsForm_page.fill_form_data_fields("Amali", "Sen", val3, "Amali.Sen@example.com", "New Zealand", "12qw#@ab")
    bugsForm_page.registration_button.click()
    expect(bugsForm_page.phone_number_error).not_to_be_visible()
    expect(bugsForm_page.success_message).to_be_visible()

# TC007-Negative: Phone Number length validation : Negative scenario
def test_phone_number_length_validation_less_than_10(bugsForm_page: BugsFormPage):
    bugsForm_page.phone_number.fill("12345")  # number <10
    val4 = bugsForm_page.phone_number.input_value()
    assert bugsForm_page.phone_number_length(val4) is False
    
    # Try to submit the form
    bugsForm_page.fill_form_data_fields("Amali", "Sen", val4, "Amali.Sen@example.com", "New Zealand", "12qw#@ab")
    bugsForm_page.registration_button.click()
    expect(bugsForm_page.phone_number_error).to_be_visible()   
    expect(bugsForm_page.phone_number_error).to_contain_text("The phone number should")
    
# -------------------------------------------------------------Test Cases - Email Address Field Validation-------------------------------------------------------------------
# TC008-Positive: Email format validation : Positive scenario
def test_email_format_validation(bugsForm_page: BugsFormPage):
    bugsForm_page.email_address.fill("Amali.Sen@example.com")   
    val5= bugsForm_page.email_address.input_value()
    #assert re.fullmatch(bugsForm_page.EMAIL_REGEX, val5)
    assert bugsForm_page.is_valid_email(val5) is True
    
    # Try to submit the form
    bugsForm_page.fill_form_data_fields("Amali", "Sen", "1234567890", val5, "New Zealand", "12qw#@ab")
    bugsForm_page.registration_button.click()
    expect(bugsForm_page.success_message).to_be_visible() # user successfully created

# TC008-Negative: Email format validation : Negative scenario
def test_email_format_validation_negative(bugsForm_page: BugsFormPage):
    bugsForm_page.email_address.fill("Amali.Senexample.com")
    val6= bugsForm_page.email_address.input_value()
    assert bugsForm_page.is_valid_email(val6) is False  # Invalid email format
    
    # Try to submit the form
    bugsForm_page.fill_form_data_fields("Amali", "Sen", "1234567890", val6, "New Zealand", "12qw#@ab")
    bugsForm_page.registration_button.click()
    expect(bugsForm_page.success_message).not_to_be_visible()

#TC017: Validate Registration Successful
def test_successful_user_registration(bugsForm_page: BugsFormPage):
    bugsForm_page.fill_form_data_fields("Amali", "Sen", "1234567890", "Amali.Sen@example.com", "New Zealand", "12qw#@ab")
    bugsForm_page.registration_button.click()
    expect(bugsForm_page.success_message).to_be_visible()
    expect(bugsForm_page.success_message).to_contain_text("Successfully registered the")
    
# -------------------------------------------------------------Test Cases - Password Field Validation-------------------------------------------------------------------
# TC012-Positive: Password length validation : Positive scenario
def test_password_length_validation_with_upperbound(bugsForm_page: BugsFormPage):
    pw= "123456789asdfg23456h"
    bugsForm_page.password.fill(pw) # Valid length 20
    val7 = bugsForm_page.password.input_value()
    assert bugsForm_page.password_length(val7) is True
    
    # Try to submit the form
    bugsForm_page.fill_form_data_fields("Amali", "Sen", "1234567890", "Amali.Sen@example.com", "New Zealand", val7)
    bugsForm_page.registration_button.click()
    expect(bugsForm_page.success_message).to_be_visible()
    
def test_password_length_validation_with_lowerbound(bugsForm_page: BugsFormPage):
    pw= "123456"
    bugsForm_page.password.fill(pw) # Valid length 6
    val8 = bugsForm_page.password.input_value()
    assert bugsForm_page.password_length(val8) is True  
    
    # Try to submit the form
    bugsForm_page.fill_form_data_fields("Amali", "Sen", "1234567890", "Amali.Sen@example.com", "New Zealand", val8)
    bugsForm_page.registration_button.click()
    expect(bugsForm_page.success_message).to_be_visible()

def test_password_length_validation_negative(bugsForm_page: BugsFormPage):
    pw= "1234"
    bugsForm_page.password.fill(pw) # Valid length 8
    val9 = bugsForm_page.password.input_value()
    assert bugsForm_page.password_length(val9) is False

    # Try to submit the form
    bugsForm_page.fill_form_data_fields("Amali", "Sen", "1234567890", "Amali.Sen@example.com", "New Zealand", val9)
    bugsForm_page.registration_button.click()
    expect(bugsForm_page.password_error).to_be_visible()
    expect(bugsForm_page.password_error).to_contain_text("The password should contain")
    expect(bugsForm_page.success_message).not_to_be_visible()
