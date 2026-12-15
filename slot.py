#!/usr/bin/env python3
"""Проверяет, открылось ли окно напоминания ЛИНЕЙКИ, и печатает kind слота.

Пустой вывод — будить нечего. Иначе: morning | start | evening.
Расписание продублировано из reminder.json приватного репозитория:
публичный триггер не имеет доступа к приватным файлам.
"""
import datetime as dt

try:
    from zoneinfo import ZoneInfo
    TZ = ZoneInfo("Asia/Almaty")
except Exception:  # на всякий случай, если нет tzdata
    TZ = dt.timezone(dt.timedelta(hours=5))

WEEKDAY = [("07:55", "morning"), ("14:55", "start"), ("19:55", "evening")]
WEEKEND = [("10:55", "morning"), ("18:55", "evening")]

# Насколько долго после слота триггер ещё готов разбудить репозиторий.
# Cron тикает раз в 15 минут, окно в 30 минут гарантирует, что слот не пропустим.
TOLERANCE_MIN = 30


def main() -> None:
    now = dt.datetime.now(TZ)
    slots = WEEKEND if now.weekday() >= 5 else WEEKDAY
    for at, kind in slots:
        hh, mm = (int(x) for x in at.split(":"))
        t = dt.datetime.combine(now.date(), dt.time(hh, mm), tzinfo=TZ)
        if t <= now <= t + dt.timedelta(minutes=TOLERANCE_MIN):
            print(kind)
            return
    print("")


if __name__ == "__main__":
    main()
