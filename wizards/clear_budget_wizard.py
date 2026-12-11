from odoo import fields, models, api
from odoo.exceptions import UserError


class ClearBudgetWizard(models.Model):
    _name = 'orca.budget.clear.wizard'
    _description = 'Limpar Seleção de Orçamento'

    @api.model
    def default_get(self, fields_dict):
        return {}
    
    def action_confirm_clear(self):
        """Confirma a limpeza da seleção de orçamentos."""
        self.ensure_one()
        # Busca orçamentos não importados com seleção marcada
        budgets = self.env['orca.budget'].search([('importado_vendas', '=', False), ('select', '=', True)])
        
        if not budgets:
            return {'type': 'ir.actions.client',
                    'tag': 'display_notification',
                    'params': {
                        'title': 'Aviso',
                        'message': 'Nenhum orçamento selecionado para limpar.',
                        'type': 'info',
                        'sticky': False,
                    }
                }
        
        # Limpar o campo select em todos os orçamentos encontrados
        budgets.write({'select': False})
        
        # Fechar a janela
        return {'type': 'ir.actions.act_window_close'}