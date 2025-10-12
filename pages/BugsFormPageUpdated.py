from playwright.sync_api import Page, expect
import re

class BugsFormPage:
    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = f"{base_url}bugs-form"
        self.EMAIL_REGEX = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

        # Locators
        self.first_name = page.get_by_role("textbox", name="First Name")
        self.last_name = page.get_by_role("textbox", name="Last Name* Phone nunber*")
        self.phone_number_label = page.get_by_text("Phone nunber*")
        self.phone_number = page.get_by_role("textbox", name="Enter phone number")
        self.country = page.locator("#countries_dropdown_menu")
        #self.email_address = page.get_by_role("textbox", name="Enter email")
        self.email_address= page.get_by_placeholder("Enter email")
        self.password = page.get_by_role("textbox", name="Password")
        self.password_info = page.get_by_text("Psw length validation: [6,20")
        self.password_error = page.get_by_text("The password should contain")
        self.tnc_checkbox = page.get_by_text("I agree with the terms and")
        self.registration_button = page.get_by_role("button", name="Register")
        self.success_message = page.get_by_text("Successfully registered the")
        self.phone_number_error = page.get_by_text("The phone number should")
        #self.phone_number_info = page.get_by_text("Phone length validation: at")
        

    # Validation Methods
    def is_valid_email(self, email_address) -> bool:
        return bool(re.fullmatch(self.EMAIL_REGEX, email_address))
    
    ''' def number_only(value) -> bool:
        return value.isdigit()'''

    def password_length(self, value, min_length=6, max_length=20) -> bool:
        return bool(min_length <= len(value) <= max_length)

    def phone_number_length(self, value, min_length=10, max_length=15) -> bool:
        return bool(min_length <= len(value) <= max_length)

        # Functional Methods
    def navigate(self):
        self.page.goto(self.base_url)
        
    def agree_tnc(self):
        self.tnc_checkbox.click()
    
    def fill_form_data_fields(self, first_name, last_name, phone_number, email_address, country, password):
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.phone_number.fill(phone_number)
        self.country.select_option(country)
        self.email_address.fill(email_address)
        self.password.fill(password)
    
    # Message Validation Methods
    '''def is_last_name_error_displayed(self):
        expect(self.last_name_error).to_be_visible()'''
        
    def is_phone_number_error_displayed(self)->bool:
        expect(self.phone_number_error).to_be_visible()
        return True

    def is_password_error_displayed(self)->bool:
        expect(self.password_error).to_be_visible()
        return True

    def is_password_info_displayed(self)->bool:
        expect(self.password_info).to_be_visible()
        return True

    def is_phone_number_info_displayed(self)->bool:
        expect(self.phone_number_info).to_be_visible()
        return True

    def is_tnc_message_displayed(self)->bool:
        expect(self.tnc_message).to_be_visible()
        return True

    def is_registration_successful(self)->bool:
        expect(self.success_message).to_be_visible()
        expect(self.success_message).to_have_text(re.compile("Successfully registered the", re.IGNORECASE))
        return True