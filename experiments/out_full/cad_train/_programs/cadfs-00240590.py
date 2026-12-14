import sand3d as s3d

WIDTH = 1164
HEIGHT = 675
DEPTH = 18
LEG_INNER_X = 100
LEG_OUTER_X = WIDTH - LEG_INNER_X
OPENING_HEIGHT = 275
OPENING_TOP = 325
CORNER_RADIUS = 50

profile = s3d.poly([
    (-WIDTH / 2, HEIGHT),
    (-WIDTH / 2, 0),
    (-WIDTH / 2 + LEG_INNER_X, 0),
    (-WIDTH / 2 + LEG_INNER_X, OPENING_HEIGHT),
    s3d.arc(center=(-WIDTH / 2 + LEG_INNER_X + CORNER_RADIUS, OPENING_HEIGHT), r=CORNER_RADIUS, start=90, end=180),
    (WIDTH / 2 - LEG_INNER_X - CORNER_RADIUS, OPENING_TOP),
    s3d.arc(center=(WIDTH / 2 - LEG_INNER_X - CORNER_RADIUS, OPENING_HEIGHT), r=CORNER_RADIUS, start=270, end=360),
    (WIDTH / 2 - LEG_INNER_X, 0),
    (WIDTH / 2, 0),
    (WIDTH / 2, HEIGHT),
])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH, both=True)
s3d.transform(part, z=DEPTH / 2, rx=90)