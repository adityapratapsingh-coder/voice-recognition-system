"""
UI / functional tests for the VoiceRecog app (Playwright).

Live speech recognition depends on the browser's Web Speech API, a real microphone
and an online speech service, so it can't be tested deterministically. These tests
therefore verify the interface and interactions (modes, language, controls) instead.
"""
import re
from playwright.sync_api import Page, expect


def test_page_title_and_header(page: Page, base_url):
    page.goto(base_url + "/")
    expect(page).to_have_title(re.compile("Voice Recognition"))
    expect(page.locator("h1")).to_contain_text("VoiceRecog")
    expect(page.get_by_text(re.compile("Real-Time Speech Recognition"))).to_be_visible()


def test_default_mode_is_live(page: Page, base_url):
    page.goto(base_url + "/")
    expect(page.locator("#mLive")).to_have_class(re.compile(r"\bactive\b"))
    expect(page.locator("#mChunk")).not_to_have_class(re.compile(r"\bactive\b"))


def test_switch_to_accurate_mode(page: Page, base_url):
    page.goto(base_url + "/")
    page.click("#mChunk")
    expect(page.locator("#mChunk")).to_have_class(re.compile(r"\bactive\b"))
    expect(page.locator("#mLive")).not_to_have_class(re.compile(r"\bactive\b"))


def test_language_selector_options(page: Page, base_url):
    page.goto(base_url + "/")
    lang = page.locator("#lang")
    expect(lang).to_be_visible()
    assert lang.locator("option").count() >= 5
    lang.select_option("hi-IN")
    expect(lang).to_have_value("hi-IN")


def test_record_button_present(page: Page, base_url):
    page.goto(base_url + "/")
    expect(page.locator("#btn")).to_be_visible()


def test_action_buttons_exist(page: Page, base_url):
    page.goto(base_url + "/")
    # Copy / Download / Clear live in the DOM (revealed once there's a transcript)
    for cls in ("button.bc", "button.bd", "button.bx"):
        expect(page.locator(cls)).to_have_count(1)
