

def test_external_links_open_new_tab(client):
    import re

    for path in ("/", "/about/", "/services/", "/contact/"):
        html = client.get(path).get_data(as_text=True)
        for tag in re.findall(r'<a href="https?://[^>]+>', html):
            assert 'target="_blank"' in tag, (path, tag)
            assert 'rel="noopener noreferrer"' in tag, (path, tag)
