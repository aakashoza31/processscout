import sand3d as s3d

WIDTH = 50.8
HEIGHT = 50.8
DEPTH = 50.8
POCKET_DEPTH = 25.4
PROFILE_CENTER_HEIGHT = 9.77
body = s3d.box("Body", WIDTH, HEIGHT, DEPTH)
# Measured vertices of the five-sided pocket outline in local sketch coordinates.
PROFILE_POINTS = [
    (6.35, 0.0),
    (-6.35, 0.0),
    (-10.27, 12.07),
    (0.0, 19.53),
    (10.27, 12.07),
]
profile = s3d.poly(PROFILE_POINTS)
frame = s3d.Frame((-25.4, 0, -PROFILE_CENTER_HEIGHT), normal=(1, 0, 0), up=(0, 0, 1))
tool = s3d.extrude("Pocket", profile, POCKET_DEPTH, on=frame)
s3d.cut(body, tool)