import sand3d as s3d
import math
OUTER_RADIUS = 30.0
WALL_THICKNESS = 2.0
BARREL_LENGTH = 80.0
M5_HOLE_DIAMETER = 5.0
FILLET_RADIUS = 0.5
HOLE_CENTER_RADIUS = OUTER_RADIUS - WALL_THICKNESS / 2
OFFSET = HOLE_CENTER_RADIUS / 1.41
body = s3d.cylinder("Barrel", OUTER_RADIUS * 2, BARREL_LENGTH)
inner_depth = BARREL_LENGTH - 2 * WALL_THICKNESS
cavity = s3d.at(s3d.cylinder("Inner cavity", 2 * (OUTER_RADIUS - WALL_THICKNESS), inner_depth), z=WALL_THICKNESS)
s3d.cut(body, cavity)
cut_one = s3d.at(s3d.box("First cut box", BARREL_LENGTH, 2 * OUTER_RADIUS, 2 * OUTER_RADIUS), y=OUTER_RADIUS / 2, z=-OUTER_RADIUS)
cut_two = s3d.at(s3d.box("Second cut box", BARREL_LENGTH, 2 * OUTER_RADIUS, 2 * OUTER_RADIUS), x=OUTER_RADIUS / 2, z=-OUTER_RADIUS)
s3d.cut(body, cut_one, cut_two)
s3d.hole(body, M5_HOLE_DIAMETER, on=s3d.Frame((-OFFSET, -OFFSET, BARREL_LENGTH)))
s3d.fillet(body, FILLET_RADIUS, edges="top")