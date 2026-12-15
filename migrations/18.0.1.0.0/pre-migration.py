# -*- coding: utf-8 -*-
"""
Pre-migration script for orcamento module to version 18.0.1.0.0

This script runs BEFORE the module is updated to the new version.
Use it for data transformations that need to happen before the new code is loaded.
"""
import logging

_logger = logging.getLogger(__name__)


def migrate(cr, version):
    """Pre-migration operations for 18.0.1.0.0"""
    _logger.info("Starting pre-migration for orcamento to 18.0.1.0.0")
    
    # No pre-migration data transformations needed for this version
    # The migration mainly involves API changes (tree->list, attrs removal, etc.)
    # which are handled by the view definitions themselves.
    
    _logger.info("Pre-migration for orcamento to 18.0.1.0.0 completed")