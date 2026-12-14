import sand3d as s3d

WIDTH = 25.4
HEIGHT = 50.8
WALL = 3.175
CORNER_OFFSET = WALL
INNER_START = 9.525
INNER_TOP = 47.625
INNER_BOTTOM = 3.175
LENGTH = 444.5
INSIDE_RADIUS = 6.35

profile = s3d.poly([
    (0, 0),
    (0, HEIGHT),
    (WIDTH, HEIGHT),
    (WIDTH, INNER_TOP),
    (INNER_START, INNER_TOP),
    s3d.arc(center=(INNER_START, INNER_TOP - INSIDE_RADIUS), r=INSIDE_RADIUS, start=90, end=180),
    (CORNER_OFFSET, INNER_BOTTOM + INSIDE_RADIUS),
    s3d.arc(center=(INNER_START, INNER_BOTTOM + INSIDE_RADIUS), r=INSIDE_RADIUS, start=180, end=270),
    (WIDTH, INNER_BOTTOM),
    (WIDTH, 0),
])
channel = s3d.extrude("Channel", profile, LENGTH, both=True)
s3d.at(channel, z=LENGTH / 2)