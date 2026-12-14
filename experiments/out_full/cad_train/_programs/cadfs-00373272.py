import sand3d as s3d

WIDTH = 640.0
HEIGHT = 530.0
CORNER_RADIUS = 20.0
ARCH_RADIUS = 240.0
THICKNESS = 3.0
OPENING_LEFT = 430.0
OPENING_RIGHT = 580.0
OPENING_BOTTOM = 380.0
OPENING_TOP = 480.0

profile = s3d.poly([
    (CORNER_RADIUS, HEIGHT),
    (WIDTH - CORNER_RADIUS, HEIGHT),
    s3d.arc(center=(WIDTH - CORNER_RADIUS, HEIGHT - CORNER_RADIUS), r=CORNER_RADIUS, start=90, end=0),
    (WIDTH, 0),
    (WIDTH - 2 * CORNER_RADIUS, 0),
    s3d.arc(center=(WIDTH / 2, 0), r=ARCH_RADIUS, start=0, end=180),
    (0, 0),
    (0, HEIGHT - CORNER_RADIUS),
    s3d.arc(center=(CORNER_RADIUS, HEIGHT - CORNER_RADIUS), r=CORNER_RADIUS, start=180, end=90),
])
panel = s3d.extrude("Extruded profile", profile, THICKNESS * 2)
s3d.pocket(panel, s3d.rect(OPENING_RIGHT - OPENING_LEFT, OPENING_TOP - OPENING_BOTTOM), depth=THICKNESS * 2, on=s3d.Frame(((OPENING_LEFT + OPENING_RIGHT) / 2, (OPENING_BOTTOM + OPENING_TOP) / 2, THICKNESS * 2)))
s3d.transform(panel, x=-WIDTH / 2, y=-HEIGHT / 2)