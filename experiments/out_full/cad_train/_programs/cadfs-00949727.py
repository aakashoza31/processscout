import sand3d as s3d

OUTER_HALF = 38.1
OUTER_STRAIGHT_HALF = 28.575
OUTER_RADIUS = OUTER_HALF - OUTER_STRAIGHT_HALF
INNER_HALF = 33.3375
INNER_STRAIGHT_HALF = 28.575
INNER_RADIUS = INNER_HALF - INNER_STRAIGHT_HALF
START_OFFSET = 25.4
EXTRUDE_DEPTH = 2341.5625
END_Z = START_OFFSET + EXTRUDE_DEPTH
LOWER_CHAMFER_LENGTH = 131.98
UPPER_CHAMFER_LENGTH = 131.98

outer_profile = s3d.rect(OUTER_HALF * 2, OUTER_HALF * 2, r=OUTER_RADIUS)
inner_profile = s3d.rect(INNER_HALF * 2, INNER_HALF * 2, r=INNER_RADIUS)
part = s3d.extrude("frame", outer_profile, EXTRUDE_DEPTH)
void = s3d.extrude("inside", inner_profile, EXTRUDE_DEPTH)
s3d.cut(part, void)
part = s3d.at(part, z=-START_OFFSET)
lower_plane = s3d.Frame((0, 0, LOWER_CHAMFER_LENGTH / 2), normal=(LOWER_CHAMFER_LENGTH / (2 * OUTER_HALF), 0, 1))
part = s3d.split(part, lower_plane, keep="above")
upper_plane = s3d.Frame((0, 0, EXTRUDE_DEPTH - UPPER_CHAMFER_LENGTH / 2), normal=(-UPPER_CHAMFER_LENGTH / (2 * OUTER_HALF), 0, 1))
part = s3d.split(part, upper_plane, keep="below")