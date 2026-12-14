import sand3d as s3d
OVERALL_LENGTH = 30.0
OUTER_DIAMETER = 40.0
BORE_DIAMETER = 16.0
RIB_OUTER_DIAMETER = 30.0
RIB_HEIGHT = 5.0
HOLE_DIAMETER = 5.5
HOLE_SPACING = 15.0
CHAMFER_DISTANCE = 1.0
FILLET_INNER = 0.5
GROOVE_DIAMETER = 20.0
GROOVE_DEPTH = 2.0
GROOVE_Z = OVERALL_LENGTH / 2.0
POCKET_WIDTH = 6.0
POCKET_HEIGHT = 4.0
POCKET_DEPTH = 2.5
POCKET_OFFSET = 8.0
rib_start = (OVERALL_LENGTH - RIB_HEIGHT) / 2.0
lower = s3d.cylinder("lower", OUTER_DIAMETER, rib_start)
upper = s3d.cylinder("upper", OUTER_DIAMETER, OVERALL_LENGTH - rib_start - RIB_HEIGHT)
s3d.at(upper, z=rib_start + RIB_HEIGHT)
rib = s3d.cylinder("waist", RIB_OUTER_DIAMETER, RIB_HEIGHT)
s3d.at(rib, z=rib_start)
collar = s3d.join(lower, upper, rib)
s3d.hole(collar, BORE_DIAMETER)
s3d.hole(collar, HOLE_DIAMETER, depth=OUTER_DIAMETER, on=[s3d.Frame((0, 0, (OVERALL_LENGTH - HOLE_SPACING) / 2.0), normal=(1, 0, 0)), s3d.Frame((0, 0, (OVERALL_LENGTH + HOLE_SPACING) / 2.0), normal=(1, 0, 0))])
groove = s3d.tube("groove cutter", GROOVE_DIAMETER, BORE_DIAMETER, GROOVE_DEPTH)
s3d.at(groove, z=GROOVE_Z - GROOVE_DEPTH)
s3d.cut(collar, groove)
s3d.pocket(collar, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=s3d.Frame((POCKET_OFFSET, 0, OVERALL_LENGTH), normal=(0, 0, 1)))