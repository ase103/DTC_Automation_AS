import pytest
import re
from playwright.sync_api import Page, expect
from pages.BugsFormPage import BugsFormPage


@pytest.fixture
def bugsForm_page(page):
    nav = BugsFormPage(page)
    nav.page.goto("https://qa-practice.netlify.app/bugs-form.html")
    return nav


# -------------------------------------------------------------Test Cases - Mandatory Fields-------------------------------------------------------------------
# TC001: Last Name Mandatory field validation
def test_last_name_mandatory_field_validation(bugsForm_page: BugsFormPage):
    # Leave last name empty and try to submit with other mandatory fields valid
    bugsForm_page.first_name.fill("Amali")
    bugsForm_page.last_name.fill("")
    bugsForm_page.phone_number.fill("1234567890")
    bugsForm_page.email_address.fill("Amali.Sen@example.com")
    bugsForm_page.password.fill("12qw#@ab")
    bugsForm_page.registration_button.click()
    if not (bugsForm_page.last_name.input_value()):
        #expect(bugsForm_page.last_name).to_have_attribute("Last Name required", "true") 
        expect(bugsForm_page.success_message).not_to_be_visible()

# TC002: Phone Number Field is Mandatory
def test_phone_number_field_is_mandatory(bugsForm_page: BugsFormPage):
    # Leave phone number empty and try to submit with other mandatory fields valid
    bugsForm_page.first_name.fill("Amali")
    bugsForm_page.last_name.fill("Sen")
    bugsForm_page.phone_number.fill("")
    bugsForm_page.email_address.fill("Amali.Sen@example.com")
    bugsForm_page.password.fill("12qw#@ab")
    bugsForm_page.registration_button.click()
    if not (bugsForm_page.phone_number.input_value()):
        expect(bugsForm_page.success_message).not_to_be_visible()
        expect(bugsForm_page.phone_number_error).to_be_visible()
    
# TC003: Email Address Field is Mandatory
def test_email_address_field_is_mandatory(bugsForm_page: BugsFormPage):
    # Leave email address empty and try to submit with other mandatory fields valid
    bugsForm_page.first_name.fill("Amali")
    bugsForm_page.last_name.fill("Sen")
    bugsForm_page.phone_number.fill("1234567890")
    bugsForm_page.email_address.fill("")
    bugsForm_page.password.fill("12qw#@ab")
    bugsForm_page.registration_button.click()
    if not (bugsForm_page.email_address.input_value()):
        expect(bugsForm_page.success_message).not_to_be_visible()
    
# TC004: Password Field is Mandatory
def test_password_field_is_mandatory(bugsForm_page: BugsFormPage):
    # Leave password empty and try to submit with other mandatory fields valid
    bugsForm_page.first_name.fill("Amali")
    bugsForm_page.last_name.fill("Sen")
    bugsForm_page.phone_number.fill("1234567890")
    bugsForm_page.email_address.fill("Amali.Sen@example.com")
    bugsForm_page.password.fill("")
    bugsForm_page.registration_button.click()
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
    expect(val1).to_be_digit()
    
    # Try to submit the form
    bugsForm_page.first_name.fill("Amali")
    bugsForm_page.last_name.fill("Sen")
    bugsForm_page.phone_number.fill("1234567890")
    bugsForm_page.email_address.fill("Amali.Sen@example.com")
    bugsForm_page.password.fill("12qw#@ab")
    bugsForm_page.registration_button.click()
    expect(bugsForm_page.phone_number_error).not_to_be_visible()
    
    
# TC006-Negative: Phone Number field to accept only numbers : Negative scenario
def test_phone_number_field_to_accept_only_numbers(bugsForm_page: BugsFormPage):
    bugsForm_page.phone_number.fill("12345jjkklnny")
    val2 = bugsForm_page.phone_number.input_value()
    assert not val2.isdigit()
    
    # Try to submit the form
    bugsForm_page.first_name.fill("Amali")
    bugsForm_page.last_name.fill("Sen")
    bugsForm_page.phone_number.fill("12345jjkklnny")
    bugsForm_page.email_address.fill("Amali.Sen@example.com")
    bugsForm_page.password.fill("12qw#@ab")
    bugsForm_page.registration_button.click()
    expect(bugsForm_page.phone_number_error).to_be_visible()    
    expect(bugsForm_page.phone_number_error).to_have_text("The phone number should*")


# TC007-Positive: Phone Number length validation : Positive scenario
def test_phone_number_length_validation(bugsForm_page: BugsFormPage):
    bugsForm_page.phone_number.fill("01234567899") # Valid length 10 or more
    val3 = bugsForm_page.phone_number.input_value()
    assert 10 <= len(val3) <= 15
    #expect(bugsForm_page.phone_number_length(len(val3),10,15)).to_be_true()
    
    # Try to submit the form
    bugsForm_page.first_name.fill("Amali")
    bugsForm_page.last_name.fill("Sen")
    bugsForm_page.phone_number.fill("10123456789")
    bugsForm_page.email_address.fill("Amali.Sen@example.com")
    bugsForm_page.password.fill("12qw#@ab")
    bugsForm_page.registration_button.click()
    expect(bugsForm_page.phone_number_error).not_to_be_visible()

# TC007-Negative: Phone Number length validation : Negative scenario
def test_phone_number_length_validation(bugsForm_page: BugsFormPage):
    bugsForm_page.phone_number.fill("12345")  # number <10
    val4 = bugsForm_page.phone_number.input_value()
    assert len(val4) < 10
    #expect(bugsForm_page.phone_number_length(len(val),10,15)).to_be_false()
    
    # Try to submit the form
    bugsForm_page.first_name.fill("Amali")
    bugsForm_page.last_name.fill("Sen")
    bugsForm_page.phone_number.fill("112345")
    bugsForm_page.email_address.fill("Amali.Sen@example.com")
    bugsForm_page.password.fill("12qw#@ab")
    bugsForm_page.registration_button.click()
    expect(bugsForm_page.phone_number_error).to_be_visible()   
    expect(bugsForm_page.phone_number_error).to_have_text("Phone length validation: at*")
    
# -------------------------------------------------------------Test Cases - Email Address Field Validation-------------------------------------------------------------------
# TC008-Positive: Email format validation : Positive scenario
def test_email_format_validation(bugsForm_page):
    bugsForm_page.email_address.fill("Amali.Sen@example.com")
    val5= bugsForm_page.email_address.input_value()
    assert re.fullmatch(bugsForm_page.EMAIL_REGEX, val5) is not None
    #expect(bugsForm_page.email_format(val5)).to_be_true()

# TC008-Negative: Email format validation : Negative scenario
def test_email_format_validation(bugsForm_page):
    bugsForm_page.email_address.fill("Amali.Senexample.com")
    val5= bugsForm_page.email_address.input_value()
    assert re.fullmatch(bugsForm_page.EMAIL_REGEX, val5) is not None
    #expect(bugsForm_page.email_format(val5)).to_be_true()

#TC017: Validate Registration Successful
def test_successful_user_registration(bugsForm_page):
    bugsForm_page.first_name.fill("Amali")
    bugsForm_page.last_name.fill("Sen")
    bugsForm_page.phone_number.fill("112345")
    bugsForm_page.email_address.fill("Amali.Sen@example.com")
    bugsForm_page.password.fill("12qw#@ab")
    bugsForm_page.registration_button.click()
    expect(bugsForm_page.success_message).to_be_visible()

    
# -------------------------------------------------------------Test Cases - Password Field Validation-------------------------------------------------------------------
# TC012-Positive: Password length validation : Positive scenario
def test_password_length_validation(bugsForm_page: BugsFormPage):
    pw= "12qw#@ab"
    bugsForm_page.password.fill(pw) # Valid length 8
    val6 = bugsForm_page.password.input_value()
    assert 6 <= len(val6) <= 20
    #expect(bugsForm_page.password_length(len(val6),6,20)).to_be_true()
    
    # Try to submit the form
    bugsForm_page.fill_mandatory_fields("Amali", "Sen", "1234567890", "Amali.Sen@example.com", "New Zealand", pw)
    bugsForm_page.registration_button.click()
    expect(bugsForm_page.success_message).to_be_visible()
