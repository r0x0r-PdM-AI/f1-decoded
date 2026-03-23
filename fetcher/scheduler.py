"""Background scheduler for F1 Decoded. Runs the Jolpica fetch job on a schedule."""

from datetime import datetime

from apscheduler.schedulers.background import BackgroundScheduler

from fetcher.jolpica import fetch_all, backfill_missing_rounds
from fetcher.news import fetch_news


def init_scheduler():
    scheduler = BackgroundScheduler()
    fetch_all()
    backfill_missing_rounds()
    fetch_news()
    print("Backfill complete.")
    scheduler.add_job(fetch_all, "interval", minutes=60)
    scheduler.add_job(fetch_news, "interval", minutes=60)
    scheduler.start()
    print("Scheduler started — fetch job runs every 60 minutes")
    return scheduler
