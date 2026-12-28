# Copyright 2022 Madureira Ind. e Com.
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

"""
Pre-migration scripts for the 17.0 release of the orcamento module.

Executed BEFORE the module code is upgraded. The 16.0 -> 17.0 migration does
not require data transformations (all adaptations are at code level: views,
ORM attributes), so this is intentionally a no-op kept as a placeholder.
"""


def migrate(cr, version):
    """No-op pre-migration for the 17.0 version."""
    pass
