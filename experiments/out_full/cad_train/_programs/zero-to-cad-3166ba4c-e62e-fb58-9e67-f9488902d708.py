import sand3d as s3d

FRAME_THICKNESS = 5.0
LEG_WIDTH = 12.0
LEG_LENGTH = 60.0
INNER_RADIUS = FRAME_THICKNESS
OUTER_RADIUS = FRAME_THICKNESS + LEG_WIDTH
CHAMFER_SIZE = 1.0

frame = s3d.tube("Half annular frame", OUTER_RADIUS * 2, INNER_RADIUS * 2, LEG_LENGTH)
half = s3d.at(s3d.box("Positive half-space", OUTER_RADIUS, OUTER_RADIUS * 2, LEG_LENGTH + CHAMFER_SIZE * 2), x=OUTER_RADIUS / 2, z=-CHAMFER_SIZE)
s3d.intersect(frame, half)
s3d.transform(frame, x=-OUTER_RADIUS / 2)
s3d.chamfer(frame, CHAMFER_SIZE)