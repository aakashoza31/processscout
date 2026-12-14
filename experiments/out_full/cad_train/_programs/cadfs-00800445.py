import sand3d as s3d

OUTER_WIDTH = 165.0
OUTER_HEIGHT = 120.0
OUTER_CORNER_RADIUS = 6.35
TRAY_HEIGHT = 21.0
WALL_THICKNESS = 3.0
FLOOR_THICKNESS = 3.0
CUTOUT_WIDTH = 80.0
CUTOUT_HEIGHT = 100.0
CUTOUT_X = -30.33
CUTOUT_Y = -17.75
POST_RADIUS = 4.0
POST_HEIGHT = 17.5
PEG_RADIUS = 1.95
PEG_HEIGHT = 10.0
ROD_RADIUS = 1.5
ROD_LENGTH = 115.0
ROD_X = 4.67
ROD_Z = 4.55
TRAY_Y = 14.75

# Irregular mounting-post centres, shifted by the tray's original Y centre.
POST_CENTERS = [(73.67, -52.00), (73.67, 52.00), (16.67, 3.00), (-75.33, 25.00), (-30.33, -52.00)]

def mount(x, y):
    post = s3d.at(s3d.cylinder("mount post", 2 * POST_RADIUS, POST_HEIGHT), x=x, y=y, z=FLOOR_THICKNESS)
    peg = s3d.at(s3d.cylinder("mount peg", 2 * PEG_RADIUS, PEG_HEIGHT), x=x, y=y, z=FLOOR_THICKNESS + POST_HEIGHT)
    return s3d.join(post, peg)

tray = s3d.extrude("tray", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=OUTER_CORNER_RADIUS), TRAY_HEIGHT)
inner = s3d.at(s3d.extrude("tray cavity", s3d.rect(OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS, r=OUTER_CORNER_RADIUS - WALL_THICKNESS), TRAY_HEIGHT), z=FLOOR_THICKNESS)
s3d.cut(tray, inner)
opening = s3d.at(s3d.box("floor opening", CUTOUT_WIDTH, CUTOUT_HEIGHT, FLOOR_THICKNESS), x=CUTOUT_X, y=CUTOUT_Y - TRAY_Y)
s3d.cut(tray, opening)
s3d.join(tray, [mount(x, y) for x, y in POST_CENTERS])
rod = s3d.at(s3d.cylinder("cross rod", 2 * ROD_RADIUS, ROD_LENGTH), x=ROD_X, y=ROD_LENGTH / 2, z=ROD_Z, rx=90)
s3d.join(tray, rod)