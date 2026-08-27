from odoo import models, fields, api
from odoo.exceptions import UserError, ValidationError


class MiniPurchaseRequest(models.Model):
    _name = "mini.purchase.request"
    _description = "Mini Purchase Request"
    
    name = fields.Char(
        string="Request Title",
        required=True,
    )
    
    quantity = fields.Integer(
        string="Quantity",
        default=1,
    )
    
    unit_price = fields.Float(
        string="Unit Price",
    )
    
    total = fields.Float(
        string="Total",
        compute="_compute_total",
        store=True,
    )
    
    state = fields.Selection(
        [
            ("draft", "Draft"),
            ("submitted", "Submitted"),
            ("approved", "Approved"),
        ],
        string="Status",
        default="draft",
        required=True,
    )
    
    requested_by_id = fields.Many2one(
        "res.users",
        string="Requested By",
        default=lambda self: self.env.user,
        required=True,
    )
    
    line_ids = fields.One2many(
        "mini.purchase.request.line",
        "request_id",
        string="Items",
    )
    
    @api.depends("line_ids.subtotal")
    def _compute_total(self):
        for record in self:
            record.total = sum(record.line_ids.mapped("subtotal"))
            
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
            
    def action_submit(self):
        self.ensure_one()
        
        if self.state != "draft":
            raise UserError(
                "Only draft requests can be submitted."
            )
        
        self.state = "submitted"
        
    def action_approve(self):
        self.ensure_one()
        
        if self.state != "submitted":
            raise UserError(
                "Only submitted requests can be approved."
            )
        
        self.state = "approved"