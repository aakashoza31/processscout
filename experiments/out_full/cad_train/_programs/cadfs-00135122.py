import sand3d as s3d

WIDTH = 25
HEIGHT = 50
STRAIGHT_HEIGHT = 45
CORNER_RADIUS = HEIGHT - STRAIGHT_HEIGHT
TOP_FLAT_START = CORNER_RADIUS
TOP_FLAT_END = WIDTH - CORNER_RADIUS
DEPTH = 140

profile = s3d.poly([
    (0, 0),
    (WIDTH, 0),
    (WIDTH, STRAIGHT_HEIGHT),
    s3d.arc(center=(TOP_FLAT_END, STRAIGHT_HEIGHT), r=CORNER_RADIUS, start=0, end=90),
    (TOP_FLAT_START, HEIGHT),
    s3d.arc(center=(TOP_FLAT_START, STRAIGHT_HEIGHT), r=CORNER_RADIUS, start=90, end=180),
])
part = s3d.extrude("ExtrudedRoundedProfile", profile, DEPTH)