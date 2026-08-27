from odoo import models, fields, api
from odoo.exceptions import ValidationError


class MiniPurchaseRequestLine(models.Model):
    _name = "mini.purchase.request.line"
    _description = "Mini Purchase Request Line"
    
    request_id = fields.Many2one(
        "mini.purchase.request",
        string="Purchase Request",
        required=True,
        ondelete="cascade",
    )
    
    item_name = fields.Char(
        string="Item",
        required=True,
    )
    
    quantity = fields.Integer(
        string="Quantity",
        default=1,
        required=True,
    )
    
    unit_price = fields.Float(
        string="Unit Price",
        required=True,
    )
    
    subtotal = fields.Float(
        string="Subtotal",
        compute="_compute_subtotal",
        store=True,
    )
    
    @api.depends("quantity", "unit_price")
    def _compute_subtotal(self):
        for record in self:
            record.subtotal = record.quantity * record.unit_price
            
    @api.constrains("quantity", "unit_price")
    def _check_quantity_and_price(self):
        for record in self:
            if record.quantity <= 0:
                raise ValidationError(
                    "Quantity must be greater than zero."
                )
                
            if record.unit_price < 0:
                raise ValidationError(
                    "Unit Price cannot be negative."
                )