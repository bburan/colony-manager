"""View-only accounts: every write is refused server-side, and pages render
without add/edit/delete controls."""
import re

import pytest
from sqlalchemy import select

from colony_manager.models import User

from .factories import (
    make_animal, make_breeding_pair, make_confocal_image, make_ear,
    make_litter, make_user,
)

# Endpoints a view-only user may POST to (see ``_READ_ONLY_WRITE_ENDPOINTS``).
ALLOWED = {
    'auth.logout_user', 'auth.change_password',
    'main.set_species', 'main.set_age_unit', 'main.set_event_sort_dir',
}

# hx-get/hx-post at a modal endpoint, any hx-post, or a POST form.
EDIT_CONTROL = re.compile(
    r'hx-get="[^"]*modal[^"]*"|hx-post=|method="post"', re.IGNORECASE,
)


def _login(app, user):
    client = app.test_client()
    with client.session_transaction() as sess:
        sess['_user_id'] = str(user.id)
        sess['_fresh'] = True
    return client


@pytest.fixture
def viewer(db_session):
    return make_user(db_session, email='vet@example.com', read_only=True)


@pytest.fixture
def viewer_client(app, viewer):
    return _login(app, viewer)


def _urls(app, predicate):
    """One concrete URL per matching rule; argument values are arbitrary
    because the read-only check runs before the view."""
    for rule in app.url_map.iter_rules():
        if rule.endpoint == 'static' or not predicate(rule):
            continue
        values = {
            arg: (1 if rule._converters[arg].__class__.__name__ == 'IntegerConverter'
                  else 'x')
            for arg in rule.arguments
        }
        yield rule.endpoint, rule.build(values, append_unknown=False)[1]


def test_every_post_endpoint_refused(app, viewer_client):
    checked = 0
    for endpoint, url in _urls(
        app, lambda r: 'POST' in r.methods and r.endpoint not in ALLOWED,
    ):
        resp = viewer_client.post(url)
        assert resp.status_code == 403, (endpoint, url, resp.status_code)
        checked += 1
    assert checked > 50


def test_every_modal_endpoint_refused(app, viewer_client):
    checked = 0
    for endpoint, url in _urls(app, lambda r: r.endpoint.endswith('_modal')):
        resp = viewer_client.get(url)
        assert resp.status_code == 403, (endpoint, url, resp.status_code)
        checked += 1
    assert checked > 25


def test_preferences_and_own_account_still_allowed(viewer_client):
    # Session-only display preferences redirect back rather than 403.
    for url in ['/set-age-unit/day', '/set-species/-1']:
        assert viewer_client.post(url).status_code == 302, url
    assert viewer_client.get('/auth/change-password').status_code == 200


@pytest.fixture
def records(db_session):
    animal = make_animal(db_session)
    pair = make_breeding_pair(db_session)
    make_litter(db_session, breeding_pair=pair)
    ear = make_ear(db_session, animal=animal)
    make_confocal_image(db_session, ear=ear)
    return {'animal': animal, 'pair': pair, 'ear': ear}


def _pages(records):
    return [
        '/',
        '/animals/',
        f"/animals/{records['animal'].id}",
        '/cages/',
        f"/cages/{records['animal'].cage_id}",
        '/breeding/',
        f"/breeding/{records['pair'].id}",
        '/studies/',
        '/histology/',
        f"/histology/ears/{records['ear'].id}",
        '/histology/grid',
        '/calendar',
        '/animals/unmatched-data',
        '/animals/unrated-data',
        '/animals/analysis-scoreboard',
    ]


def test_pages_render_without_edit_controls(viewer_client, records):
    for url in _pages(records):
        resp = viewer_client.get(url, follow_redirects=True)
        assert resp.status_code == 200, url
        html = resp.get_data(as_text=True)
        # The nav bar's preference forms are the only POSTs left.
        html = re.sub(r'<form method="post"[^>]*action="/set-[^"]*".*?</form>',
                      '', html, flags=re.S)
        found = EDIT_CONTROL.findall(html)
        assert not found, (url, found)


def test_editor_still_sees_edit_controls(logged_in_client, records):
    html = logged_in_client.get(
        f"/animals/{records['animal'].id}").get_data(as_text=True)
    assert EDIT_CONTROL.search(html)


def test_admin_can_toggle_read_only(logged_in_client, db_session):
    user = make_user(db_session, email='toggle@example.com')
    resp = logged_in_client.post(f'/auth/{user.id}/update', data={
        'first_name': user.first_name, 'last_name': user.last_name,
        'email': user.email, 'active': 'y', 'read_only': 'y',
    })
    assert resp.status_code == 302
    db_session.expire_all()
    assert db_session.get(User, user.id).read_only is True


def test_admin_cannot_be_made_read_only(logged_in_client, db_session):
    user = make_user(db_session, email='boss@example.com', admin=True)
    logged_in_client.post(f'/auth/{user.id}/update', data={
        'first_name': user.first_name, 'last_name': user.last_name,
        'email': user.email, 'active': 'y', 'read_only': 'y',
    })
    db_session.expire_all()
    assert db_session.get(User, user.id).read_only is False
