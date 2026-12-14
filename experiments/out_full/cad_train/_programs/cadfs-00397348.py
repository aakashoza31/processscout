import sand3d as s3d

PLATE_WIDTH = 151.75
PLATE_HEIGHT = 151.44
PLATE_THICKNESS = 2.54
CORNER_RADIUS = 5.08
HOLE_X = 59.32
HOLE_Y = -2.67
HOLE_DIAMETER = 7.61

plate = s3d.extrude("rounded_plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.fillet(plate, PLATE_THICKNESS / 2, edges="top bottom")
s3d.hole(plate, HOLE_DIAMETER, on=(HOLE_X, HOLE_Y))
s3d.transform(plate, x=-(-0.266), y=-0.176)