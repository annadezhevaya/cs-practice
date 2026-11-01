def parse_event(line):
    line = line.split(' ')
    if len(line) >= 3: 
        time, level, *message = line
        message = ' '.join(message).strip()
        return {"time": time, "level": level, "message": message}
    if len(line) < 3:
        raise ValueError("Неверное число полей")
    time = time.split("-")
    if not time[0].isdigit():
        raise ValueError('Дата не число')
    if not level == "DEBUG" or not level == "INFO" or not level == "WARNING" or not level == "ERROR":
        raise ValueError('Неправильный уровень')
    return {}