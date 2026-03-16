"""Background scheduler for F1 Decoded. Runs the Jolpica fetch job on a schedule."""

from datetime import datetime

from apscheduler.schedulers.background import BackgroundScheduler

from fetcher.jolpica import fetch_all


def init_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_job(fetch_all, "interval", minutes=60, next_run_time=datetime.now())
    scheduler.start()
    print("Scheduler started — fetch job runs every 60 minutes")
    return scheduler
