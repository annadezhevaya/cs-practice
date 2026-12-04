def count_by_extension(paths):
    counts = {}
    for path in paths:
        name = path.split("/")[-1]
        if "." in name[1:]:
            ext = name.split(".")[-1].lower()
        else:
            ext = ""
        if ext in counts:
            counts[ext] += 1
        else:
            counts[ext] = 1
    return counts

def deepest_path(paths):
    if len(paths) == 0:
        return ""
    return min(paths, key=lambda p: (-p.count("/"), p))

def human_size(n_bytes):
    units = ["Б", "КБ", "МБ", "ГБ", "ТБ"]
    size = n_bytes
    i = 0
    while size >= 1024 and i < len(units) - 1:
        size = size / 1024
        i += 1
    if i == 0:
        return f"{n_bytes} Б"
    return f"{size:.1f} {units[i]}"