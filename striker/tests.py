# -*- coding: utf-8 -*-
#
# Copyright (c) 2024 Wikimedia Foundation and contributors.
# All Rights Reserved.
#
# This file is part of Striker.
#
# Striker is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# Striker is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with Striker.  If not, see <http://www.gnu.org/licenses/>.


def test_e400(client):
    response = client.get("/e400")
    assert response.status_code == 400
    assert b"400 Bad Request" in response.content


def test_pages_carry_the_content_security_policy(client):
    response = client.get("/auth/login/")
    assert "default-src 'none'" in response["Content-Security-Policy"]


def test_footer_links_the_deployed_commit(client, settings):
    settings.GIT_HEAD = "640c2ff053793219674fac8954fad67780b4d2e2"
    content = client.get("/auth/login/").content.decode()
    assert (
        'Running <a href="https://gerrit.wikimedia.org/r/plugins/gitiles/labs/striker/+/'
        '640c2ff053793219674fac8954fad67780b4d2e2" class="striker-link">640c2ff0</a>.'
    ) in content


def test_footer_omits_a_head_that_is_not_a_commit(client, settings):
    settings.GIT_HEAD = "ref: refs/heads/main"
    assert "Running" not in client.get("/auth/login/").content.decode()
