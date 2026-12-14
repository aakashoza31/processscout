import sand3d as s3d

OUTER_WIDTH = 9
OUTER_LENGTH = 31
INNER_WIDTH = 6.35
INNER_LENGTH = 28.15
THICKNESS = 2

frame = s3d.extrude("Rectangular_Frame", s3d.rect(OUTER_WIDTH, OUTER_LENGTH), THICKNESS)
s3d.pocket(frame, s3d.rect(INNER_WIDTH, INNER_LENGTH))