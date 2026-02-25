{
    'name': 'Contact Visibility Control',
    'version': '1.0.0',
    'category': 'Contacts',
    'summary': 'Control contact visibility based on user roles',
    'description': """
        Contact Visibility Control Module
        ==================================
        This module controls the visibility of contacts for different user types:
        - Salespersons can only see customers
        - Purchase users can only see vendors
        - Normal employees can only see their colleagues (employees)
        - Project managers can only see project clients
        
        Features:
        ---------
        * Record rules for contact filtering based on user groups
        * Automatic visibility control for res.partner
        * Integration with sales, purchase, and project modules
    """,
    'author': 'ARTIFICIUM',
    'website': 'https://www.artificium.dz',
    'support': 'support@artificium.dz',
    'price': 29.99,
    'currency': 'EUR',
    'images': ['static/description/banner.png'],
    'depends': [
        'base',
        'contacts',
        'sale',
        'purchase',
        'hr',
        'project',
    ],
    'data': [
        'security/contact_security_groups.xml',
        'security/ir.model.access.csv',
        'security/contact_security_rules.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'OPL-1',
}
