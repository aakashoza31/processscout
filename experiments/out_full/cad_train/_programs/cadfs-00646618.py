import sand3d as s3d

SIDE_LENGTH = 45
EXTRUSION_DEPTH = 80
EXTRUSION_OFFSET = 25

part = s3d.extrude("ExtrudedSquare", s3d.rect(SIDE_LENGTH, SIDE_LENGTH), EXTRUSION_DEPTH)