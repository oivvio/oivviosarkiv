#!/usr/bin/env python
# -*- coding: utf-8 -*- #
from __future__ import unicode_literals

AUTHOR = u'Oivvio Polite'
SITENAME = u'Oivvios arkiv'
SITEURL = 'https://oivviosarkiv.polite.se'

PATH = 'content'

THEME = './martin-pelican-theme'
TIMEZONE = 'Europe/Stockholm'

DEFAULT_LANG = u'sv'
OG_LOCALE = 'sv_SE'
DEFAULT_DATE_FORMAT = '%Y-%m-%d'

# Feed generation is usually not desired when developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None


DEFAULT_PAGINATION = 10

ARTICLE_URL = '{date:%Y}/{date:%m}/{date:%d}/{slug}/'
ARTICLE_SAVE_AS = '{date:%Y}/{date:%m}/{date:%d}/{slug}/index.html'

DISPLAY_PAGES_ON_MENU = False  # Pages added explicitly via MENUITEMS instead
DISPLAY_CATEGORIES_ON_MENU = False

# wp-content/ and oaimages/ hold media recovered from the Wayback Machine at
# the paths the old WordPress/hand-made site used.
STATIC_PATHS = ['images', 'pdfs', 'audio', 'extra', 'wp-content', 'oaimages']
# extra/ and wp-content/ hold plain HTML files (redirect stubs, a JabRef export) that must be copied as-is,
# not parsed as articles or pages.
ARTICLE_EXCLUDES = ['pages', 'extra', 'wp-content']
PAGE_EXCLUDES = ['extra', 'wp-content']
# Drafts are not published at all (Pelican's default puts them under /drafts/,
# publicly reachable).
DRAFT_SAVE_AS = ''
DRAFT_URL = ''
DRAFT_PAGE_SAVE_AS = ''
DRAFT_PAGE_URL = ''
EXTRA_PATH_METADATA = {
    'extra/CNAME': {'path': 'CNAME'},
    'extra/robots.txt': {'path': 'robots.txt'},
    # Old URLs that used to be 301-redirected by nginx before the move to
    # GitHub Pages, which can't do server-side redirects.
    'extra/redirects/white-like-me.html': {'path': 'white-like-me/index.html'},
    'extra/redirects/om-arkivet.html': {'path': 'om-arkivet/index.html'},
    # Duplicate import of the same text; the copy without -2 is kept.
    'extra/redirects/undersk-rttsvsendet-i-stllet-2.html':
        {'path': '2004/06/07/undersk-rttsvsendet-i-stllet-2/index.html'},
    # Old slug contained a literal soft hyphen (%c2%ad)
    'extra/redirects/luften-2014.html':
        {'path': '2014/09/17/luften-i-\u00addebatten-ar-unken-och-instangd-2014/index.html'},
}

# 'sitemap' renders templates/sitemap.html to sitemap.xml, '404' gives GitHub
# Pages a custom not-found page. tags/categories/authors overview pages are
# left out: nothing links to them and they are thin.
DIRECT_TEMPLATES = ['index', 'archives', 'sitemap', '404']
SITEMAP_SAVE_AS = 'sitemap.xml'

# SEO / structured data, used by the theme
SITE_DESCRIPTION = (u'Oivvio Polite – texter, radioinslag och intervjuer från '
                    u'Expressen, Dagens Nyheter och Sveriges Radio, och boken '
                    u'White like me.')
PERSON_DESCRIPTION = u'Svensk skribent och programmerare, född 1972 i Stockholm.'
DEFAULT_OG_IMAGE = '/images/09-1_oivvio.jpg'
# Profiles that are about the same person. Emitted as invisible
# <link rel="me"> tags in <head> and listed as schema.org sameAs.
SOCIAL_PROFILES = [
    ('Mastodon', 'https://mastodon.social/@oivvio'),
    ('GitHub', 'https://github.com/oivvio'),
    ('Medium', 'https://medium.com/@oivvio'),
]
SAME_AS = [url for _, url in SOCIAL_PROFILES] + [
    'https://mediadiversified.org/category/oivvio-polite/',
    'https://www.wikidata.org/wiki/Q67429441',
    'https://libris.kb.se/auth/301915',
    'https://viaf.org/viaf/78763796',
]
MENUITEMS = [
    ('Hem', '/'),
    ('OM', '/pages/om-arkivet.html'),
    ('WHITE LIKE ME', '/pages/white-like-me.html'),
    ('ALLA TEXTER', '/archives.html'),
]

RELATIVE_URLS = False
#RELATIVE_URLS = True
