import random
import math
import matplotlib.pyplot as plt

points = [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(20)]


cx = sum(p[0] for p in points) / len(points)
cy = sum(p[1] for p in points) / len(points)


points.sort(key=lambda p: math.atan2(p[1] - cy, p[0] - cx))


closed = points + [points[0]]


xs, ys = zip(*closed)
plt.plot(xs, ys, "b-")
plt.scatter(*zip(*points), color="red", zorder=3)
plt.title("20 points connected with no crossing lines")
plt.show()
