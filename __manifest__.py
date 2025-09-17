{
    'name': 'Recruitment Sequence',
    'version': '1.0',
    'category': 'Human Resources',
    'summary': 'Custom sequences for recruitment applications and positions',
    'description': 'Adds custom sequences to recruitment applications and positions.',
    'author': 'Your Name',
    'depends': ['base', 'hr_recruitment'],
    'data': [
        'data/recruitment_sequence.xml',
        'views/recruitment_application_views.xml',
        'views/recruitment_position_views.xml',
    ],
    'installable': True,
    'application': False,
}