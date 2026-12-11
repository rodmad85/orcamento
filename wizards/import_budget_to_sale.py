from odoo import fields, models, api
from odoo.exceptions import UserError


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def action_import_budget(self):
        self.ensure_one()
        # Busca orçamentos não importados que tenham seleção marcada
        budgets = self.env['orca.budget'].search([('importado_vendas', '=', False), ('select', '=', True)])
        if not budgets:
            raise UserError('Selecione um orçamento para importar.')
        
        order = self
        for budget in budgets:
            # Importar linhas do orçamento para o pedido de venda
            for material_line in budget.material_line_ids:
                mo_valor = material_line.custo_horas
                mo = int(material_line.total_horas) if material_line.total_horas else 0
                vals = {
                    'order_id': order.id,
                    'product_id': material_line.product_id.id,
                    'name': material_line.product_id.display_name,
                    'product_uom_qty': material_line.quantity,
                    'product_uom': material_line.product_id.uom_id.id,
                    'mp': material_line.custo_mp_comercial_total,
                    'mo_valor': mo_valor,
                    'mo': mo,
                    'mo_total': mo * mo_valor,
                    'terc': material_line.custo_terceiros,
                }
                self.env['sale.order.line'].create(vals)
            
            # Marcar como importado para vendas
            budget.importado_vendas = True
            # Limpar a seleção após importar
            budget.select = False
        
        return {'type': 'ir.actions.act_window_close'}