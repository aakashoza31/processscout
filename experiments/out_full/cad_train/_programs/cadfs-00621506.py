import sand3d as s3d

MAIN_WIDTH = 228.6
MAIN_HEIGHT = 228.6
TAB_LENGTH = 114.3
TAB_HEIGHT = 76.2
TAB_Y0 = 76.2
BODY_DEPTH = 25.4
OUTER_RADIUS = 12.7
POCKET_MARGIN = 20.32
POCKET_RADIUS = 6.35
POCKET_DEPTH = 6.35
HOLE_RADIUS = 9.525
HOLE_X = -79.375
HOLE_Y = -114.3

outline = s3d.poly([
    (-57.15, -114.3), (158.75, -114.3),
    s3d.arc((158.75, -101.6), OUTER_RADIUS, start=270, end=360),
    (171.45, 101.6),
    s3d.arc((158.75, 101.6), OUTER_RADIUS, start=0, end=90),
    (-44.45, 114.3),
    s3d.arc((-44.45, 101.6), OUTER_RADIUS, start=90, end=180),
    (-57.15, 38.1), (-57.15, 38.1), (-158.75, 38.1),
    s3d.arc((-158.75, 25.4), OUTER_RADIUS, start=90, end=180),
    (-171.45, -25.4),
    s3d.arc((-158.75, -25.4), OUTER_RADIUS, start=180, end=270),
    (-57.15, -38.1), (-57.15, -114.3)
])
body = s3d.extrude("Body", outline, BODY_DEPTH)
s3d.pocket(body, s3d.rect(MAIN_WIDTH - 2 * POCKET_MARGIN, MAIN_HEIGHT - 2 * POCKET_MARGIN, r=POCKET_RADIUS), depth=POCKET_DEPTH, on=body.face("top").move(x=57.15))
s3d.hole(body, 2 * HOLE_RADIUS, on=(HOLE_X - 57.15, HOLE_Y + 114.3))