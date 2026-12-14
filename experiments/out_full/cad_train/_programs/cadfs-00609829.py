import sand3d as s3d

HALF_WIDTH = 26.97
CORNER_RADIUS = 4.445
PLATE_THICKNESS = 2.54
HOLE_RADIUS = 7.9375
HOLE_DEPTH = 0.0254

plate = s3d.extrude("RoundedPlate", s3d.rect(2 * HALF_WIDTH, 2 * HALF_WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=plate.face("top"))