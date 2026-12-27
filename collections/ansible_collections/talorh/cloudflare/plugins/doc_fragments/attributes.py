# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later

from __future__ import annotations


class ModuleDocFragment:
    """What every resource module supports."""

    DOCUMENTATION = r"""
attributes:
  check_mode:
    description: Reports what would change without changing it.
    support: full
  diff_mode:
    description: Shows the object before and after the change. Secret values are hidden.
    support: full
  idempotent:
    description: Running the task again with the same options changes nothing.
    support: full
"""

    INFO = r"""
attributes:
  check_mode:
    description: The module only reads, so it does the same thing in check mode.
    support: full
  diff_mode:
    description: The module changes nothing, so there is no difference to show.
    support: N/A
  idempotent:
    description: The module only reads.
    support: full
"""
