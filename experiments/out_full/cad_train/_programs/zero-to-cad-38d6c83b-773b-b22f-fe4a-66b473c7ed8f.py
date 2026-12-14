import sand3d as s3d

OUTER_RADIUS = 30.0
BEARING_RADIUS = 15.0
WALL_THICKNESS = 3.0
BEARING_WIDTH = 20.0
FILLET_RADIUS = 2.0
BOLT_HOLE_DIAMETER = 4.0
BOLT_PATTERN_RADIUS = 22.0
BOLT_COUNT = 6

body = s3d.cylinder("Bearing housing", OUTER_RADIUS * 2, BEARING_WIDTH / 2)
cavity = s3d.tube("Shell cavity", (OUTER_RADIUS - WALL_THICKNESS) * 2, (BEARING_RADIUS + WALL_THICKNESS) * 2, BEARING_WIDTH / 2 - 2 * WALL_THICKNESS)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.pocket(body, s3d.circle(BEARING_RADIUS * 2), depth=WALL_THICKNESS / 2, on=body.face("top"))
s3d.pocket(body, s3d.circle(BEARING_RADIUS * 2), depth=WALL_THICKNESS / 2, on=body.face("bottom"))
s3d.hole(body, BOLT_HOLE_DIAMETER, on=s3d.ring(BOLT_COUNT, BOLT_PATTERN_RADIUS))
s3d.fillet(body, FILLET_RADIUS, edges="top bottom")