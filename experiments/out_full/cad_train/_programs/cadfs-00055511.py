import sand3d as s3d

OUTER_RADIUS = 76.2
HEIGHT = 152.4
BOTTOM_FILLET_RADIUS = 12.7
WALL_THICKNESS = 6.35
NOTCH_RADIUS = 12.7
NOTCH_DEPTH = 25.4
NOTCH_COUNT = 4

profile = s3d.poly([
    (0, 0),
    (OUTER_RADIUS - BOTTOM_FILLET_RADIUS, 0),
    s3d.arc(center=(OUTER_RADIUS - BOTTOM_FILLET_RADIUS, BOTTOM_FILLET_RADIUS), r=BOTTOM_FILLET_RADIUS, start=-90, end=0),
    (OUTER_RADIUS, HEIGHT),
    (OUTER_RADIUS - WALL_THICKNESS, HEIGHT),
    (OUTER_RADIUS - WALL_THICKNESS, WALL_THICKNESS),
    (0, WALL_THICKNESS),
])
body = s3d.revolve("CupShell", profile)
cavity = s3d.cylinder("cavity", (OUTER_RADIUS - WALL_THICKNESS) * 2, HEIGHT - WALL_THICKNESS)
s3d.cut(body, s3d.at(cavity, z=WALL_THICKNESS))
notches = s3d.cylinder("notches", NOTCH_RADIUS * 2, NOTCH_DEPTH)
s3d.cut(body, s3d.at(notches, on=s3d.ring(NOTCH_COUNT, OUTER_RADIUS), z=HEIGHT - NOTCH_DEPTH))