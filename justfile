# Oivvios arkiv. Run `just` to list recipes.

port := "8000"

[private]
default:
    @just --list --unsorted

# Install/update the virtualenv from uv.lock
sync:
    uv sync

# Dev server with autoreload on localhost:8000 (`just port=8080 serve` to change)
serve: sync
    uv run pelican content -s pelicanconf.py -e 'SITEURL=""' --autoreload --listen --port {{port}}

# Production build into output/ (what GitHub Actions deploys)
publish: sync
    uv run pelican content -s publishconf.py

# Production build served locally, with root-relative links
preview: sync
    uv run pelican content -s publishconf.py -e 'SITEURL=""' --listen --port {{port}}

# Remove generated files
clean:
    rm -rf output

# Upgrade locked dependencies (pelican is pinned in pyproject.toml)
upgrade:
    uv lock --upgrade
