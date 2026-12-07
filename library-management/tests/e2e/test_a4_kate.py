from playwright.sync_api import expect

def test_member_deletion_persists_after_reload(page):
    """
    confirms a deleted member will stay deleted after page is reloaded
    """
    # open page
    page.goto("http://localhost:5000/ui/members")

    # enter member info
    page.get_by_label("Name").fill("Alice Smith")
    page.get_by_label("Email").fill("alice@example.com")

    # add member
    page.get_by_role("button", name="Add Member").click()
    expect(page.get_by_text("Alice Smith")).to_be_visible()

    # delete member and ensure successful deletion
    alice_row = page.locator("tr").filter(has_text="Alice Smith")
    alice_row.get_by_role("button", name="Delete").click()
    expect(page.get_by_text("Alice Smith")).not_to_be_visible()

    #reload page and confirm deletion persists
    page.reload()
    expect(page.get_by_text("Alice Smith")).not_to_be_visible()

def test_cannot_register_member_with_invalid_email(page):
    """
    confirms form does not process an attempt to register a member with an invalid email address
    """
    # open page
    page.goto("http://localhost:5000/ui/members")
    
    # enter member info including invalid email address
    page.get_by_label("Name").fill("Alice Smith")
    page.get_by_label("Email").fill("alice.bademail")

    #check email is not valid
    email_input = page.locator("input[name='email']")
    assert not email_input.evaluate("(element) => element.checkValidity()")

    # attempt add member and confirm member not added
    page.get_by_role("button", name="Add Member").click()
    expect(page.get_by_text("Alice Smith")).to_have_count(0)
    page.pause() 
