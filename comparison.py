from app.data import find_player, get_stats

def compare_players(name1, name2):
    p1 = find_player(name1)
    p2 = find_player(name2)

    if not p1 or not p2:
        return None, None, None, None

    df1 = get_stats(p1)
    df2 = get_stats(p2)

    if df1 is None or df2 is None:
        return None, None, None, None

    return df1, df2, p1["name"], p2["name"]
