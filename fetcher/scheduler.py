"""Background scheduler for F1 Decoded. Runs the Jolpica and news fetches on a schedule."""

import threading
from datetime import datetime

from apscheduler.schedulers.background import BackgroundScheduler

from fetcher.jolpica import fetch_all, backfill_missing_rounds
from fetcher.news import fetch_news

# Set once the first fetch after startup has finished, whether or not it worked.
# /api/health reports "starting" until then.
startup_done = threading.Event()
_started = False


def startup_fetch():
    """First fetch after a deploy: everything the site shows, then news."""
    try:
        fetch_all()
        backfill_missing_rounds()
        fetch_news()
        print("Startup fetch complete.")
    finally:
        startup_done.set()


def is_ready():
    """True once the startup fetch has run. Always True where no scheduler runs."""
    return startup_done.is_set() or not _started


def init_scheduler():
    """Start the scheduler without waiting on any outside calls.

    The startup fetch runs in the background straight away, so the web server
    is up in seconds. Before, about 45 calls to Jolpica, Wikimedia and the RSS
    feeds ran while the app was being imported, and one slow response could
    stall a deploy.
    """
    global _started
    scheduler = BackgroundScheduler()
    scheduler.add_job(startup_fetch, next_run_time=datetime.now())
    scheduler.add_job(fetch_all, "interval", minutes=60)
    scheduler.add_job(fetch_news, "interval", minutes=60)
    scheduler.start()
    _started = True
    print("Scheduler started: startup fetch running, then every 60 minutes")
    return scheduler
