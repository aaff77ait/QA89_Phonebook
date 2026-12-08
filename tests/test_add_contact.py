import random
from models.contact import Contact
from pages.add_contact_page import ContactPage


def test_add_contact_success_all_fields(authenticated_driver):
    contact_page = ContactPage(authenticated_driver)
    random_suffix = random.randint(1, 1000000)

    contact = Contact(
        "Boobas",
        "Bobchinski",
        f"05012{random_suffix}",
        f"test_fok{random_suffix}@gmail.com",
        "TelAviv",
        "QA"
    )

    print("Testing add_contact.py", random_suffix)

    contact_page.open_contact_form()
    contact_page.fill_contact_form(contact)
    contact_page.submit_contact()

    assert contact_page.contact_card_visible(contact.phone)


def test_add_contact_success_req_fields(authenticated_driver):
    contact_page = ContactPage(authenticated_driver)
    random_suffix = random.randint(1, 1000000)

    contact = Contact(
        "Boobas",
        "Bobchinski",
        f"05012{random_suffix}",
        f"test_fok{random_suffix}@gmail.com",
        "TelAviv",
        ""
    )

    print("Testing add_contact.py", random_suffix)

    contact_page.open_contact_form()
    contact_page.fill_contact_form(contact)
    contact_page.submit_contact()

    assert contact_page.contact_card_visible(contact.phone)