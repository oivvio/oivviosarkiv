Oivvios arkiv
=============

Källkoden till https://oivviosarkiv.polite.se, byggd med [Pelican](https://getpelican.com).

Migrerade oivviosarkiv.polite.se till Pelican i december 2015. Temat
`martin-pelican-theme` är utcheckat från GitHub och inkluderat i projektet med
diverse modifikationer.

Kräver [uv](https://docs.astral.sh/uv/) och [just](https://just.systems).

    just serve     # utvecklingsserver med autoreload på http://localhost:8000
    just preview   # produktionsbygget, serverat lokalt
    just publish   # produktionsbygge till output/
    just clean     # ta bort output/

Beroenden ligger i `pyproject.toml` och är låsta i `uv.lock`.

Publicering
-----------

En push till `master` bygger sajten och publicerar den på GitHub Pages
(`.github/workflows/deploy.yml`). Domänen sätts av `content/extra/CNAME`.
