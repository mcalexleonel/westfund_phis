import pandas as pd
import pyodbc
import logging
from apscheduler.schedulers.background import BackgroundScheduler
from django_apscheduler.jobstores import DjangoJobStore, register_events, register_job

logger = logging.getLogger(__name__)

def get_db_connection():
    conn = pyodbc.connect(
        'DRIVER={ODBC Driver 17 for SQL Server};'
        'SERVER=RPSQLRP01;'
        'DATABASE=paragonreporting;'
        'UID=martineza;'
        'PWD=EsmeraldaClaire7.'
    )
    return conn

def create_report():
    try:
        conn = get_db_connection()
        query = "SELECT * FROM your_table"  # Replace with your SQL query
        df = pd.read_sql(query, conn)
        report_path = 'report.xlsx'
        df.to_excel(report_path, index=False)
        conn.close()
        logger.info(f"Report generated and saved to {report_path}")
    except Exception as e:
        logger.error("Failed to create report", exc_info=True)

def start_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_jobstore(DjangoJobStore(), 'default')

    @register_job(scheduler, 'cron', hour=9, minute=0, id='daily_report_job')
    def daily_report_job():
        create_report()

    register_events(scheduler)
    scheduler.start()
    logger.info("Scheduler started!")