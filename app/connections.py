from collections import defaultdict
import asyncio

connections = defaultdict(list)

def add_connection(channel: str, queue: asyncio.Queue):
    connections[channel].append(queue)

def remove_connection(channel: str, queue: asyncio.Queue):
    if queue in connections[channel]:
        connections[channel].remove(queue)

def get_connections(channel: str):
    return connections[channel]