import sand3d as s3d

OUTER_WIDTH = 63.5
OUTER_LENGTH = 146.05
TRAY_HEIGHT = 25.4
WALL_THICKNESS = 3.175
FLOOR_THICKNESS = 6.35
PIN_HEIGHT = 19.05
EDGE_RADIUS = 2.54
INNER_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS
INNER_LENGTH = OUTER_LENGTH - 2 * WALL_THICKNESS
CAVITY_DEPTH = TRAY_HEIGHT - FLOOR_THICKNESS

# The four individually measured post centres (mm) and radii (mm), rounded to 0.01.
POST_DATA = [
    (-6.44, 27.30, 0.90),
    (3.01, 27.40, 1.27),
    (-7.22, 5.97, 1.88),
    (3.79, 6.65, 1.95),
]

def post(name, x, y, radius):
    return s3d.at(s3d.cylinder(name, 2 * radius, PIN_HEIGHT), x=x, y=y, z=FLOOR_THICKNESS)

tray = s3d.box("Tray", OUTER_WIDTH, OUTER_LENGTH, TRAY_HEIGHT)
s3d.pocket(tray, s3d.rect(INNER_WIDTH, INNER_LENGTH), depth=CAVITY_DEPTH, on=tray.face("top"))
s3d.join(tray, [post(f"Post_{index}", x, y, radius) for index, (x, y, radius) in enumerate(POST_DATA, start=1)])
s3d.soften(tray, EDGE_RADIUS, angle=30)