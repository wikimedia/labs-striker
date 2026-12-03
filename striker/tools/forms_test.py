# Copyright (c) 2026 Wikimedia Foundation and contributors.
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

from types import SimpleNamespace

from django.conf import settings
from django.db import connections

import striker.tools.cache
from striker.tools.forms import MaintainersForm
from striker.tools.models import Maintainer, ToolUser


def test_maintainers_form_renders_selected_ldap_entries(monkeypatch):
    ldap_entries = {
        Maintainer.base_dn: [
            (f"uid=alice,{Maintainer.base_dn}", {"uid": [b"alice"], "cn": [b"Alice"]}),
        ],
        ToolUser.base_dn: [
            (
                f"uid=tools.bot,{ToolUser.base_dn}",
                {"uid": [b"tools.bot"], "cn": [b"tools.bot"]},
            ),
        ],
    }
    monkeypatch.setattr(
        connections["ldap"], "search_s", lambda base, **kwargs: ldap_entries[base]
    )
    monkeypatch.setattr(
        striker.tools.cache,
        "get_openstack_users",
        lambda: {
            settings.OPENSTACK_USER_ROLE: ["alice"],
            settings.OPENSTACK_ADMIN_ROLE: [],
        },
    )
    tool = SimpleNamespace(
        maintainer_ids=lambda: ["alice"], tool_member_ids=lambda: ["tools.bot"]
    )

    form = MaintainersForm(tool=tool)

    assert '<option value="alice" selected>Alice</option>' in str(form["maintainers"])
    assert '<option value="tools.bot" selected>bot</option>' in str(form["tools"])
