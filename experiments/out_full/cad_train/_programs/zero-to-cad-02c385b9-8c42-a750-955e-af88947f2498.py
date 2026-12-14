import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 60.0
HEIGHT = 30.0
WALL_THICKNESS = 5.0
VENT_DIAMETER = 12.0
VENT_COUNT = 8
FILLET_RADIUS = 2.0

part = s3d.cylinder("ShelledPart", OUTER_DIAMETER, HEIGHT)
cavity = s3d.at(s3d.cylinder("ShellCavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(part, cavity)
s3d.fillet(part, FILLET_RADIUS, edges="all")
s3d.hole(part, VENT_DIAMETER, depth=HEIGHT, on=s3d.ring(VENT_COUNT, INNER_DIAMETER / 2 + WALL_THICKNESS / 2))