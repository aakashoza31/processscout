import sand3d as s3d

BASE_WIDTH = 127.0
BASE_HEIGHT = 25.4
ARCH_INSET = 25.4
ARCH_RISE = 25.4
ARCH_RADIUS = 38.1
DEPTH = 50.8
HOLE_RADIUS = 12.7
HOLE_CENTER_X = -63.5
HOLE_CENTER_Y = 25.4

profile = s3d.poly([
    (0, 0),
    (-ARCH_INSET, 0),
    (-ARCH_INSET, ARCH_RISE),
    s3d.arc(center=(-BASE_WIDTH / 2, ARCH_RISE), r=ARCH_RADIUS, start=0, end=180),
    (-(BASE_WIDTH - ARCH_INSET), 0),
    (-BASE_WIDTH, 0),
    (-BASE_WIDTH, -BASE_HEIGHT),
    (0, -BASE_HEIGHT),
])
body = s3d.extrude("Bracket", profile, DEPTH, both=True)
s3d.hole(body, 2 * HOLE_RADIUS, on=(HOLE_CENTER_X, HOLE_CENTER_Y))