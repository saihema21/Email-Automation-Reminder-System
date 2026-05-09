import schedule
import time


def run_scheduler(job_function):

    schedule.every(1).minutes.do(job_function)

    print("Scheduler Started...")

    while True:

        schedule.run_pending()

        time.sleep(1)