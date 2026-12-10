# Daily News Bot

Multi-source news digest delivered to Telegram via GitHub Actions. Covers UK news, India news, AI/ML, SAP/SuccessFactors, GitHub trending, global top stories, and precious metals prices.

## Feeds

| Script | Source | Content |
|--------|--------|---------|
| `news.py` | BBC + NDTV RSS | UK & India top 10 headlines |
| `top_news.py` | BBC category feeds | World, UK, Tech, Business, Science |
| `ai_news.py` | 6 AI RSS feeds | AI/ML news from Verge, MIT, VentureBeat, DeepMind, OpenAI, HuggingFace |
| `sap_news.py` | SAP + Google News | SAP SuccessFactors & HR transformation |
| `github_trending.py` | GitHub Trending | Top 10 trending repos daily |
| `india_news.py` | NDTV RSS | India-specific top stories |
| `x_trends.py` | Google Trends RSS | UK & Worldwide trending topics |
| `metal_alert.py` | Yahoo Finance | Gold & Silver prices in GBP (hourly) |

## Shared Modules

| Module | Purpose | Details |
|--------|---------|---------|
| `digest_common.py` | Shared utilities | Telegram config, message splitting, send helper, dry-run printer |

## Setup

```bash
pip install -r requirements.txt
```

Set environment variables:
- `TELEGRAM_BOT_TOKEN` - your Telegram bot token
- `TELEGRAM_CHAT_ID` - target chat/channel ID

GitHub Actions routing uses category-specific bot token secrets:
- `ACCIO_BOT_TOKEN` - UK, India, Top News
- `ALWAYSNEWS_BOT_TOKEN` - SAP, AI, GitHub Trending, X/Twitter Trends
- `TELEGRAM_CHAT_ID` - target Telegram chat/channel ID

## Usage

```bash
python3 top_news.py
python3 ai_news.py
python3 metal_alert.py
```

## Automation

GitHub Actions runs the scheduled digests. See `.github/workflows/digests.yml` for the schedule and `_run-digest.yml` for the shared job.

This repository supersedes [daily-research-digest](https://github.com/SahirVhora/daily-research-digest).
