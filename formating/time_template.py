from datetime import datetime, timedelta
import pytz
# 3.11

def get_current_time(timezone='Europe/Kiev', format='%d.%m.%Y %H:%M:%S'):
    tz = pytz.timezone(timezone)
    current_time = datetime.now(tz)
    formatted_time = current_time.strftime(format)
    return formatted_time


def get_desired_time(hours, minutes):
    current_datetime = datetime.now()
    desired_datetime = datetime(
        current_datetime.year, current_datetime.month, current_datetime.day, hours, minutes
    )
    formatted_time = desired_datetime.strftime('%d.%m.%Y %H:%M:%S')
    return formatted_time


def time_difference(start_time, end_time, time_format='%d.%m.%Y %H:%M:%S'):
    start_datetime = datetime.strptime(start_time, time_format)
    end_datetime = datetime.strptime(end_time, time_format)

    time_delta = end_datetime - start_datetime
    seconds = time_delta.total_seconds()
    hours, remainder = divmod(seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{int(hours)}:{int(minutes):02d}:{int(seconds):02d}"


def previous_day(format='%Y-%m-%d', days_quantity=1):
    date_str = get_current_time(format=format)
    date_obj = datetime.strptime(date_str, format)
    new_date_obj = date_obj - timedelta(days=days_quantity)
    new_date_str = new_date_obj.strftime(format)
    return new_date_str







