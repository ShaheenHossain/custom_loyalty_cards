from odoo import fields, models, api

class LoyaltyCard(models.Model):
    _inherit = 'loyalty.card'

    custom_coupon_image = fields.Binary("Coupon Background Image")
    custom_gift_image = fields.Binary("Gift Card Background Image")

    discount_percentage = fields.Float(
        string="Discount Percentage",
        compute="_compute_discount_percentage",
        store=True,
    )

    @api.depends('program_id.reward_ids.discount', 'program_id.reward_ids.discount_mode')
    def _compute_discount_percentage(self):
        for card in self:
            discount = 0.0
            if card.program_id and card.program_id.reward_ids:
                rewards = card.program_id.reward_ids.filtered(
                    lambda r: r.reward_type == 'discount' and r.discount_mode == 'percent'
                )
                print("Rewards found for card:", card.id, rewards)  # Debug
                if rewards:
                    discount = rewards[0].discount
            card.discount_percentage = discount
            print("Discount set for card:", card.id, discount)


class LoyaltyProgram(models.Model):
    _inherit = "loyalty.program"

    discount_percentage = fields.Float(string="Discount Percentage")


    @api.depends('program_id.reward_ids.discount', 'program_id.reward_ids.discount_mode')
    def _compute_discount_percentage(self):
        for card in self:
            discount = 0.0
            if card.program_id and card.program_id.reward_ids:
                # Take the first reward that is percentage-based
                reward = card.program_id.reward_ids.filtered(
                    lambda r: r.reward_type == 'discount' and r.discount_mode == 'percent'
                )[:1]
                if reward:
                    discount = reward.discount
            card.discount_percentage = discount
