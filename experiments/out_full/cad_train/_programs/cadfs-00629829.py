import sand3d as s3d

HALF_WIDTH = 19.05
PLATE_WIDTH = 2 * HALF_WIDTH
PLATE_THICKNESS = 3.048
EDGE_BEVEL = 0.635
POCKET_RADIUS = 15.875
POCKET_DEPTH = 1.27

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(plate, EDGE_BEVEL, edges="top")
s3d.pocket(plate, s3d.circle(2 * POCKET_RADIUS), depth=POCKET_DEPTH, on=plate.face("top"))