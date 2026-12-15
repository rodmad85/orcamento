# -*- coding: utf-8 -*-
"""
Post-migration script for orcamento module to version 18.0.1.0.0

This script runs AFTER the module is updated to the new version.
Use it for data transformations that need the new code to be loaded.
"""
import logging

_logger = logging.getLogger(__name__)


def migrate(cr, version):
    """Post-migration operations for 18.0.1.0.0"""
    _logger.info("Starting post-migration for orcamento to 18.0.1.0.0")
    
    # Ensure sequences exist for the module models
    from odoo import api, SUPERUSER_ID
    from odoo.tools import config
    
    env = api.Environment(cr, SUPERUSER_ID, {})
    
    # Check and create sequences if they don't exist
    sequences = [
        ('orca.budget.seq', 'Orçamento (Listagem)', 'BGT-'),
        ('orca.purchase.list.seq', 'Lista de Compras', 'COMP-'),
    ]
    
    for code, name, prefix in sequences:
        seq = env['ir.sequence'].search([('code', '=', code)], limit=1)
        if not seq:
            env['ir.sequence'].create({
                'name': name,
                'code': code,
                'prefix': prefix,
                'padding': 5,
                'company_id': False,
            })
            _logger.info("Created sequence: %s", code)
        else:
            _logger.info("Sequence already exists: %s", code)
    
    # Update view references from tree to list in ir.ui.view if any custom views exist
    # (The view definitions in XML are already updated, this is for any user-customized views)
    views_to_update = env['ir.ui.view'].search([
        ('model', 'in', [
            'orca.budget',
            'orca.material.line',
            'orca.purchase.list',
            'orca.purchase.list.line',
            'sale.order',
            'mrp.routing.workcenter',
        ]),
        ('arch_db', 'ilike', '<tree%'),
    ])
    
    for view in views_to_update:
        if view.arch_db and '<tree' in view.arch_db:
            # Note: We don't auto-modify user views as they may have customizations
            _logger.warning(
                "View %s (id=%d) still uses <tree> tag. "
                "Consider updating to <list> for Odoo 18 compatibility.",
                view.name, view.id
            )
    
    _logger.info("Post-migration for orcamento to 18.0.1.0.0 completed")