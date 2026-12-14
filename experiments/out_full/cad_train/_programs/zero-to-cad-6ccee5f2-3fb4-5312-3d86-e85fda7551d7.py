import sand3d as s3d

RAIL_LENGTH = 90.0
OUTER_RADIUS = 20.0
WALL_THICKNESS = 5.0
COUNTERBORE_DIAMETER = 12.0
COUNTERBORE_DEPTH = 6.0
COUNTERSINK_DIAMETER = 20.0
COUNTERSINK_ANGLE = 45.0
FLAT_HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
FIRST_HOLE_OFFSET = 15.0
CHAMFER_DISTANCE = 1.0

rail = s3d.tube("Rail", OUTER_RADIUS * 2, (OUTER_RADIUS - WALL_THICKNESS) * 2, RAIL_LENGTH)
negative_side = s3d.at(s3d.box("Negative-side cutter", OUTER_RADIUS * 2, RAIL_LENGTH, OUTER_RADIUS * 2), x=-OUTER_RADIUS, z=-OUTER_RADIUS)
s3d.cut(rail, negative_side)
side = s3d.Frame((OUTER_RADIUS, 0, FIRST_HOLE_OFFSET), normal=(-1, 0, 0), up=(0, 0, 1))
s3d.hole(rail, FLAT_HOLE_DIAMETER, on=s3d.grid(1, 3, 0, HOLE_SPACING, on=side))
cb_frame = s3d.Frame((OUTER_RADIUS, 0, RAIL_LENGTH), normal=(-1, 0, 0), up=(0, 0, 1))
s3d.hole(rail, COUNTERBORE_DIAMETER, depth=COUNTERBORE_DEPTH, on=cb_frame)
s3d.chamfer(rail, CHAMFER_DISTANCE, angle=30)