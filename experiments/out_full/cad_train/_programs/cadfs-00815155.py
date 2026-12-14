import sand3d as s3d

SIDE = 20
EXTRUDE_OFFSET = 25

cube = s3d.at(s3d.box("Cube", SIDE, SIDE, SIDE), z=EXTRUDE_OFFSET)
