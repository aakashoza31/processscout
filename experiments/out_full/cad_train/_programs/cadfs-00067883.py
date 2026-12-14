import sand3d as s3d

SIDE_LENGTH = 152.4
DEPTH = 25.4

block = s3d.extrude("ExtrudedRectangle", s3d.rect(SIDE_LENGTH, SIDE_LENGTH), DEPTH)