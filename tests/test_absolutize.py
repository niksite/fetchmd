from fetchmd.core import _absolutize_html


def test_absolutize_links_and_images():
    html = """
    <html><body>
      <a href="/docs">Docs</a>
      <img src="images/logo.png" />
    </body></html>
    """
    out = _absolutize_html(html, base_url="https://example.com/base/")
    assert "https://example.com/docs" in out
    assert "https://example.com/base/images/logo.png" in out
