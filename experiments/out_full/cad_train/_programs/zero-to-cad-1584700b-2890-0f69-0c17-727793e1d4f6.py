import sand3d as s3d

PLATE_LENGTH = 100
PLATE_WIDTH = 80
PLATE_THICKNESS = 4
INNER_RADIUS = 20
CHAMFER = 0.5

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER), PLATE_THICKNESS)
s3d.pocket(plate, s3d.circle(2 * INNER_RADIUS), depth=PLATE_THICKNESS / 2, on=plate.face("top"))