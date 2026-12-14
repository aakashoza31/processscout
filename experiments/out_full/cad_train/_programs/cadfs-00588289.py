import sand3d as s3d

OUTER_RADIUS = 28.575
BODY_HEIGHT = 27.94
PATTERN_RADIUS = 27.94
CUT_DEPTH = 13.97
BOTTOM_OFFSET = 25.4
CENTER_X = 1.02
CENTER_Y = 3.14
HUB_RADIUS = 4.6
BLADE_LENGTH = 22.0
BLADE_WIDTH = 4.2
BLADE_COUNT = 8
BLADE_HEIGHT = CUT_DEPTH + 1.0
CROSS_COUNT = 4
CROSS_LENGTH = 16.5
CROSS_WIDTH = 3.0

body = s3d.cylinder("Body", OUTER_RADIUS * 2, BODY_HEIGHT)
hub = s3d.at(s3d.cylinder("Hub", HUB_RADIUS * 2, BLADE_HEIGHT), z=(BODY_HEIGHT - BLADE_HEIGHT) / 2)
blades = s3d.at(
    s3d.extrude("Blade", s3d.rect(BLADE_LENGTH, BLADE_WIDTH), BLADE_HEIGHT),
    on=s3d.ring(BLADE_COUNT, BLADE_LENGTH * 0.48),
    z=(BODY_HEIGHT - BLADE_HEIGHT) / 2,
)
ribs = s3d.at(
    s3d.extrude("Cross rib", s3d.rect(CROSS_LENGTH, CROSS_WIDTH), BLADE_HEIGHT),
    on=s3d.ring(CROSS_COUNT, CROSS_LENGTH * 0.40, start=22.5, angle=180),
    z=(BODY_HEIGHT - BLADE_HEIGHT) / 2,
)
s3d.join(body, hub, blades, ribs)