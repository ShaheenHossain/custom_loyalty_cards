{
    'name': 'Custom Loyalty Gift & Coupon Cards',
    'version': '17.0.1.0.0',
    'category': 'Marketing/Promotions',
    'summary': 'Custom Gift Cards and Coupons with Image Upload',
    'author': 'Md. Shaheen Hossain',
    'depends': ['loyalty', 'web', 'mail'],
    'data': [
        'views/loyalty_card_views.xml',
        'reports/loyalty_card_templates.xml',
        # 'reports/loyalty_report.xml',
    ],
    # 'assets': {
    #     'web.report_assets_pdf': [
    #         'custom_loyalty_cards/static/src/css/report.css',
    #     ],
    # },
    'installable': True,
    'application': False,
}
