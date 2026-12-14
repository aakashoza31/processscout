import sand3d as s3d

HALF_WIDTH = 27.94
HALF_HEIGHT = 28.4861
HOLE_X = 13.66
HOLE_RADIUS = 2.6797
THICKNESS = 12.7
CORNER_RADIUS = 5.08
EDGE_CHAMFER = 5.08

plate = s3d.extrude("Plate", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT, r=CORNER_RADIUS), THICKNESS, both=True)
s3d.hole(plate, 2 * HOLE_RADIUS, on=(HOLE_X, 0))
s3d.chamfer(plate, EDGE_CHAMFER, edges="top bottom", angle=30)
