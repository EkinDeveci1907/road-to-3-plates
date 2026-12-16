"""System test: the phone's saved copy of the app, when its link stops working."""
import functools
import http.server
import shutil
import threading

import pytest

from conftest import IPHONE, REPO


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@pytest.mark.system
@pytest.mark.parametrize("folder", ["ahmed", "shayan", "abby"])
def test_a_link_that_goes_down_still_opens_the_saved_app(browser, tmp_path, folder):
    # Arrange: one copy on its own small website, opened once so the phone saves it for offline use
    site = tmp_path / "site"
    shutil.copytree(REPO / folder, site / folder)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(site)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    ctx = browser.new_context(**IPHONE)
    ctx.route("https://raw.githubusercontent.com/**", lambda route: route.abort())
    page = ctx.new_page()
    page.goto(f"http://127.0.0.1:{server.server_port}/{folder}/")
    page.evaluate("navigator.serviceWorker.register('sw.js')")  # the app itself only does this on https
    page.wait_for_function("navigator.serviceWorker.controller !== null")
    title = page.title()

    # Act: the link goes down (like a repo made private), so every file now answers 404, and the app is opened again
    shutil.rmtree(site / folder)
    page.reload()
    page.wait_for_load_state()

    # Assert: the saved app opens, not GitHub's 404 page, and it stays saved for the next time too
    assert page.title() == title
    page.reload()
    page.wait_for_load_state()
    assert page.title() == title
    ctx.close()
    server.shutdown()
