import sand3d as s3d

HALF_WIDTH = 50
HALF_HEIGHT = 40
WIDTH = 2 * HALF_WIDTH
HEIGHT = 2 * HALF_HEIGHT
DEPTH = 10
OFFSET_DISTANCE = 25
FILLET_RADIUS = 5

part = s3d.extrude("FilletedExtrusion", s3d.rect(WIDTH, HEIGHT), DEPTH)
part = s3d.at(part, z=OFFSET_DISTANCE)
part = s3d.fillet(part, FILLET_RADIUS, edges="top")