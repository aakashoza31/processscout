import sand3d as s3d

TOTAL_LENGTH = 80.0
ARM_WIDTH = 20.0
THICKNESS = 10.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 5.0
INNER_CUT_RADIUS = 6.0
POCKET_DIAMETER = 8.0
POCKET_DEPTH = 4.0
HOLE_DIAMETER = 3.0
HOLE_DEPTH = 8.0
HOLE_SPACING = 12.0
HOLES_PER_ARM = 2
CHAMFER_DISTANCE = 1.5

half_len = TOTAL_LENGTH / 2
half_arm = ARM_WIDTH / 2
outline = [(-half_len, -half_arm), (-half_arm, -half_arm), (-half_arm, -half_len), (half_arm, -half_len), (half_arm, -half_arm), (half_len, -half_arm), (half_len, half_arm), (half_arm, half_arm), (half_arm, half_len), (-half_arm, half_len), (-half_arm, half_arm), (-half_len, half_arm)]
base = s3d.extrude("CrossBase", s3d.poly(outline), THICKNESS)
s3d.hole(base, INNER_CUT_RADIUS * 2)
rib = s3d.at(s3d.box("RaisedRib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=THICKNESS)
s3d.join(base, rib)
s3d.hole(base, POCKET_DIAMETER, depth=POCKET_DEPTH, on=s3d.ring(4, TOTAL_LENGTH / 4))
hole_radius_from_center = half_arm + HOLE_SPACING / 2
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(4, hole_radius_from_center))
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(4, hole_radius_from_center + HOLE_SPACING))