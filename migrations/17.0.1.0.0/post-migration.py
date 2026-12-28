# Copyright 2022 Madureira Ind. e Com.
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

"""
Post-migration scripts for the 17.0 release of the orcamento module.

Executed AFTER the module code is upgraded. The 16.0 -> 17.0 migration does not
require data transformations (no renamed or removed core fields are used), so
this is intentionally a no-op. Add here any data fixups needed in the future.
"""


def migrate(cr, version):
    """No-op post-migration for the 17.0 version."""
    pass
