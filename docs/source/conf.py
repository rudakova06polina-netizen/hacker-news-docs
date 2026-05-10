import os
import sys

sys.path.insert(0, os.path.abspath('..'))

project = 'Hacker News Parser'
date = '2026'
author = 'Polina'
version = 'project'

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
    'sphinx.ext.viewcode',
]

html_theme = 'sphinx_rtd_theme'
language = 'ru'
exclude_patterns = ['.ipynb_checkpoints', '**/.ipynb_checkports']

