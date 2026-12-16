

import os
import re
from collections import deque

for row in os.scandir("/input"):
    rows = open(row.path.replace("in", "out"), "w")
    for value in re.findall(r"\n\D+", open(row).read()):
        size = value.find("\n", 1)
        start = value.find("S")
        dist = [-(the > "#") for the in value] + [0] * size
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node + 1, node - 1, node + size, node - size:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[value.find("E")], file=rows)