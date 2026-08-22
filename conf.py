# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

from datetime import datetime

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Moritz Boos'
copyright = f'{datetime.now():%Y}, Moritz Boos'
author = 'Moritz Boos'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    "myst_nb",
    "ablog",
    "sphinx_design",
    "sphinx_copybutton",
    "sphinxext.opengraph",
]

templates_path = ['_templates']
exclude_patterns = [
    '_build',
    'Thumbs.db',
    '.DS_Store',
    'README.md',
    'CHANGELOG.md',
    'CONTRIBUTING.md',
    '.github',
    '.venv',
    'venv',
    'env',
    # Leftovers from the Jekyll site. Without these, Sphinx builds the old
    # site alongside the new one and every post ends up at two URLs.
    '_posts',
    '_pages',
    '_portfolio',
    '_publications',
    '_drafts',
    '_includes',
    '_layouts',
    '_data',
    'markdown_generator',
    'talkmap',
    'talkmap.ipynb',
    'files',
    '**/*~',
    # Source notebooks that the 2020 posts were written from; building them
    # too would put the same post at two URLs.
    'blog/2020/GMM_autograd.ipynb',
    'blog/2020/Surface_Contours.ipynb',
]

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'pydata_sphinx_theme'
html_static_path = ['_static']
html_title = "Moritz Boos"
html_css_files = ['custom.css']

# This is a personal site, not documentation: no "Show Source" link, and no
# per-page section navigation (the toctree is flat, so that sidebar renders
# empty on every page while still eating a column of the layout).
html_show_sourcelink = False
html_sidebars = {"**": []}

# -- Theme options -----------------------------------------------------------
html_theme_options = {
    "github_url": "https://github.com/mjboos",
    "twitter_url": "https://twitter.com/mjoboos",
    "icon_links": [
        {
            "name": "Google Scholar",
            "url": "https://scholar.google.de/citations?user=iMjcWsAAAAAJ",
            "icon": "fa-solid fa-graduation-cap",
        },
        {
            "name": "LinkedIn",
            "url": "https://www.linkedin.com/in/moritz-boos-26b6021a5",
            "icon": "fa-brands fa-linkedin",
        },
    ],
    "navbar_start": ["navbar-logo"],
    "navbar_center": ["navbar-nav"],
    "navbar_end": ["navbar-icon-links"],
    "footer_start": ["copyright"],
    "footer_end": [],
    # The homepage is a landing page; a table of contents for it is noise and
    # leaves an empty column.
    "secondary_sidebar_items": {"**": ["page-toc"], "index": []},
}

# -- ABlog options -----------------------------------------------------------
blog_title = "Moritz Boos"
# ablog generates its own "All Posts" page at blog_path. Leaving this as "blog"
# made it overwrite the built blog.md, so that page's content never rendered.
blog_path = "posts"
blog_post_pattern = "blog/*/*"
blog_baseurl = "https://mjboos.github.io"
fontawesome_included = True
post_auto_image = 1
post_auto_excerpt = 2

# -- MyST options ------------------------------------------------------------
myst_enable_extensions = [
    "colon_fence",
    "deflist",
    "html_image",
]

# Notebook execution mode - "off" to avoid executing during build
# Set to "cache" to execute and cache results
nb_execution_mode = "off"

# Let notebook-level metadata (date, author, tags) act as front matter, so
# notebook posts are picked up by ablog like the Markdown ones.
nb_metadata_to_fm = True

# -- OpenGraph options -------------------------------------------------------
ogp_site_url = "https://mjboos.github.io"
ogp_social_cards = {
    "enable": False,  # Disable for now, can enable later
}
