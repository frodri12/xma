# -*- coding: utf-8 -*-
from odoo import fields, models


class UomUom(models.Model):
    _inherit = 'uom.uom'


    l10n_xma_uomcode = fields.Many2one(
        'l10n_xma.uomcode',
        string="Código unidad de medida"
    )

    l10n_xma_uomcode_id = fields.Many2one(
        'l10n_xma.uomcode',
        string="Código unidad de medida",
        domain=[('country_id', 'in', (False, lambda self: self.env.company.country_id))]
    )

    country_id = fields.Many2one(
        'res.country',
        compute='get_country_id_from_company',
        string='País',
        help="País de la empresa",
    )

    def get_country_id_from_company(self):
        for rec in self:
            rec.country_id = self.env.company.country_id.id

class UomCategory(models.Model):
    _inherit = 'uom.category'

    country_id = fields.Many2one(
        'res.country',
        compute='get_country_id_from_company',
        string='País',
        help="País de la empresa",
    )

    def get_country_id_from_company(self):
        for rec in self:
            rec.country_id = self.env.company.country_id.id