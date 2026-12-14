import sand3d as s3d

OUTER_RADIUS = 40.0
WALL_THICKNESS = 2.0
HEIGHT = 80.0
LIP_HEIGHT = 10.0
LIP_THICKNESS = 4.0
FILLET_RADIUS = 1.0
VENT_HOLE_DIAMETER = 4.0
VENT_COUNT = 16

body = s3d.cylinder("Ventilated shell", OUTER_RADIUS * 2, HEIGHT)
cavity = s3d.at(s3d.cylinder("internal cavity", (OUTER_RADIUS - WALL_THICKNESS) * 2, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
lip = s3d.at(s3d.extrude("top lip", s3d.rect(LIP_THICKNESS * 2, LIP_HEIGHT), WALL_THICKNESS), z=HEIGHT)
s3d.fillet(lip, FILLET_RADIUS)
s3d.join(body, lip)
s3d.hole(body, VENT_HOLE_DIAMETER, depth=HEIGHT + 2 * (WALL_THICKNESS + VENT_HOLE_DIAMETER), on=s3d.ring(VENT_COUNT, OUTER_RADIUS - WALL_THICKNESS / 2))