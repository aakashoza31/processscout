import sand3d as s3d

SIDE_LENGTH = 25.4
EXTRUDE_DEPTH = 25.4
OFFSET_DISTANCE = 25.4
CHAMFER_WIDTH = 5.08

block = s3d.extrude("Chamfered block", s3d.rect(SIDE_LENGTH, SIDE_LENGTH), EXTRUDE_DEPTH)
s3d.chamfer(block, CHAMFER_WIDTH)
s3d.at(block, x=0, y=0, z=OFFSET_DISTANCE)