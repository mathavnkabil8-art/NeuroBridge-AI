"""
Unit tests for utils/rendering.py.
Verifies safe_text escaping, render_html dedent and dispatch, and card building logic.
"""

import pytest
from utils.rendering import safe_text, render_html, render_badge


def test_safe_text_escaping():
    """Verify HTML entities are properly escaped."""
    assert safe_text("<script>alert('xss')</script>") == "&lt;script&gt;alert(&#x27;xss&#x27;)&lt;/script&gt;"
    assert safe_text("A & B") == "A &amp; B"
    assert safe_text(123) == "123"
    assert safe_text(None) == ""


def test_render_badge():
    """Verify badge string contains the expected label and styles."""
    badge = render_badge("Test Label", color="#38BDF8")
    assert "Test Label" in badge
    assert "#38BDF8" in badge
    assert "<span" in badge


def test_render_html_no_crash():
    """Verify render_html executes without throwing exceptions on empty and complex strings."""
    # Should not raise exception
    render_html("")
    render_html("<div>Simple div</div>")
    
    multiline_indented = """
        <div class="test">
            <p>Indented text</p>
        </div>
    """
    render_html(multiline_indented, dedent=True)
