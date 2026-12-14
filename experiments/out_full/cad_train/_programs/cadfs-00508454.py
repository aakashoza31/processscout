import sand3d as s3d

SIDE = 16
NOTCH_WIDTH = 6
NOTCH_DEPTH = 3
PLATE_THICKNESS = 1.4
CORNER_RADIUS = 1
EDGE_RADIUS = 0.5

plate = s3d.extrude("Plate", s3d.poly([
    (-SIDE / 2, -SIDE / 2),
    (SIDE / 2 - NOTCH_WIDTH, -SIDE / 2),
    (SIDE / 2 - NOTCH_WIDTH, -SIDE / 2 + NOTCH_DEPTH),
    (SIDE / 2, -SIDE / 2 + NOTCH_DEPTH),
    (SIDE / 2, SIDE / 2),
    (-SIDE / 2, SIDE / 2),
], fillet=CORNER_RADIUS), PLATE_THICKNESS)
s3d.fillet(plate, EDGE_RADIUS, edges="top bottom")