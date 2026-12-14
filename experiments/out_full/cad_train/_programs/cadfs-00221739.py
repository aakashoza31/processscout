import sand3d as s3d

OUTER_WIDTH = 95
INNER_WIDTH = 70
TOTAL_DEPTH = 900
RECESS_DEPTH = 170
WIDE_DEPTH = TOTAL_DEPTH - RECESS_DEPTH

lower = s3d.extrude("lower", s3d.rect(INNER_WIDTH, INNER_WIDTH), RECESS_DEPTH)
upper = s3d.extrude("upper", s3d.rect(OUTER_WIDTH, OUTER_WIDTH), WIDE_DEPTH)
upper = s3d.at(upper, z=RECESS_DEPTH)
s3d.join(lower, upper)