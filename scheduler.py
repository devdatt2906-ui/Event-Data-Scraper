#!/usr/bin/env python3
"""
Automated Event Scraper Scheduler
Runs the event scraper at regular intervals
"""

import schedule
import time
import logging
from event_scraper import main
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('scraper.log'),
        logging.StreamHandler()
    ]
)

def scheduled_scrape(city="jaipur"):
    """Run the scraper on schedule"""
    logging.info("="*50)
    logging.info(f"Scheduled scrape started at {datetime.now()}")
    try:
        main(city)
        logging.info("Scheduled scrape completed successfully")
    except Exception as e:
        logging.error(f"Scheduled scrape failed: {str(e)}")
    logging.info("="*50)

def run_scheduler(city="jaipur", interval_hours=6):
    """
    Run the scheduler
    Args:
        city: City to scrape events for
        interval_hours: How often to run the scraper (in hours)
    """
    logging.info(f"Starting scheduler for {city}")
    logging.info(f"Will run every {interval_hours} hours")
    
    # Run immediately on start
    scheduled_scrape(city)
    
    # Schedule regular runs
    schedule.every(interval_hours).hours.do(scheduled_scrape, city=city)
    
    # Keep running
    while True:
        schedule.run_pending()
        time.sleep(60)  # Check every minute

if __name__ == "__main__":
    import sys
    
    city = sys.argv[1] if len(sys.argv) > 1 else "jaipur"
    interval = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    
    run_scheduler(city, interval)
