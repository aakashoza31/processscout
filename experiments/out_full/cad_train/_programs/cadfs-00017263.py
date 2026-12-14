import sand3d as s3d

OVERALL_WIDTH = 150.0
OVERALL_HEIGHT = 100.0
CORNER_RADIUS = 20.0
THICKNESS = 30.0
HOLE_RADIUS = 15.0
HOLE_DEPTH = 15.0
BEVEL_WIDTH = 2.0

plate = s3d.extrude("RoundedPlate", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT, r=CORNER_RADIUS), THICKNESS)
s3d.chamfer(plate, BEVEL_WIDTH, edges="top bottom", angle=20)
s3d.hole(plate, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=plate.face("top"))