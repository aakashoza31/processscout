import sand3d as s3d
OUTER_DIAMETER = 80
LENGTH = 50
WALL_THICKNESS = 5
RIM_FILLET_RADIUS = 3

body = s3d.cylinder("Closed vented cylinder", OUTER_DIAMETER, LENGTH)
cavity = s3d.at(s3d.cylinder("Interior cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.soften(body, RIM_FILLET_RADIUS, angle=30)