def parse_event(line):
    line = line.strip()             
    parts = line.split(' ')
    if len(parts) < 3:
        raise ValueError("Неверное число полей")
    time, level, *message = parts
    message = ' '.join(message)
    if level not in ("DEBUG", "INFO", "WARNING", "ERROR"):
        raise ValueError("Неправильный уровень")
    return {"time": time, "level": level, "message": message}

def count_levels(lines):
    counts = {}
    for line in lines:
        if line.strip() == "":   
            continue
        try:
            event = parse_event(line)
            level = event["level"]
        except ValueError:
            level = "BROKEN"
        if level in counts:
            counts[level] += 1
        else:
            counts[level] = 1
    return counts

def top_errors(lines, n):
    freq = {}
    for line in lines:
        if line.strip() == "":
            continue
        try:
            event = parse_event(line)
        except ValueError:
            continue                
        if event["level"] == "ERROR":
            message = event["message"]
            if message in freq:
                freq[message] += 1
            else:
                freq[message] = 1

    result = []
    for message in freq:
        result.append([message, freq[message]])
    # сначала по убыванию количества, при равенстве по алфавиту
    result.sort(key=lambda pair: (-pair[1], pair[0]))
    return result[:n]

def format_report(counts, errors):
    text = "Отчёт по журналу\n\n"
    for level in sorted(counts):     # уровни по алфавиту
        text += f"{level}: {counts[level]}\n"
    text += "\nЧастые ошибки:\n"
    for message, count in errors:
        text += f"- {message} — {count}\n"
    return text