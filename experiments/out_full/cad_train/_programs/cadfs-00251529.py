import sand3d as s3d

OUTER_RADIUS = 27.25
INNER_RADIUS = 25.5
BASE_DEPTH = 2.0
RAISED_DEPTH = 2.0
SEGMENT_COUNT = 96

base = s3d.cylinder("SteppedCircularSolid", OUTER_RADIUS * 2, BASE_DEPTH)
raised = s3d.at(s3d.cylinder("raised section", INNER_RADIUS * 2, RAISED_DEPTH), z=BASE_DEPTH)
s3d.join(base, raised)
