import time
from datetime import datetime

import schedule


class Company:
    def __init__(self, name, collection_time=None):
        self.name = name
        self.collection_time = collection_time


def work(company):
    print(f"{company.name} 데이터 수집!")


def work_before_six(company):
    if datetime.now().hour < 18:
        work(company)


def main():
    company1 = Company("1번 회사", "07:30")
    company2 = Company("2번 회사")
    company3 = Company("3번 회사")

    #매일 오전 7시30분에 수집
    schedule.every().day.at(company1.collection_time).do(work, company1)
    
    #1시간 마다 수집
    schedule.every().hour.do(work, company2)
    
    # 30분마다 확인하고 오후 6시 전까지만 수집
    schedule.every(30).minutes.do(work_before_six, company3)

    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    main()
