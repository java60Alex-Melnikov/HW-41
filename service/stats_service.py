from collections import defaultdict

REQUEST_STATS = defaultdict(int)

def increment_request_count(username: str):
    REQUEST_STATS[username] += 1

def get_stats():
    return dict(REQUEST_STATS)
