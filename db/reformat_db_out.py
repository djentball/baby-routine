import arrow


def floor_to_seconds(time_date):
    return arrow.get(time_date, 'YYYY-MM-DD HH:mm:ss.SSSSSS').floor('second')


def str_to_seconds(time_str: str):
    hours, minutes, seconds = map(int, time_str.split(':'))
    total_seconds = hours * 3600 + minutes * 60 + seconds
    return total_seconds


def seconds_to_str(seconds: int):
    return arrow.get(seconds).format('H:mm:ss')

