import sand3d as s3d

SIDE = 10
OFFSET_DISTANCE = 1
EXTRUDE_HEIGHT = 5

part = s3d.extrude("OffsetSquare", s3d.rect(SIDE + 2 * OFFSET_DISTANCE, SIDE + 2 * OFFSET_DISTANCE, r=OFFSET_DISTANCE), EXTRUDE_HEIGHT)
s3d.at(part, z=0)
