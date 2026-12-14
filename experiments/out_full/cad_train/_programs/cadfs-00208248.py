import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 80.0
PLATE_THICKNESS = 7.85
OUTER_CORNER_RADIUS = 5.0
EDGE_ROUND_RADIUS = 1.0
COUNTERBORE_DIAMETER = 65.0
COUNTERBORE_DEPTH = 1.0
BORE_DIAMETER = 50.0
BORE_DEPTH = 25.0

plate = s3d.extrude("Distance Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=OUTER_CORNER_RADIUS), PLATE_THICKNESS)
s3d.transform(plate, z=-PLATE_THICKNESS / 2)
s3d.chamfer(plate, EDGE_ROUND_RADIUS, edges="top bottom", angle=30.0)
s3d.hole(plate, BORE_DIAMETER, depth=BORE_DEPTH)
s3d.pocket(plate, s3d.circle(COUNTERBORE_DIAMETER), depth=COUNTERBORE_DEPTH, on=plate.face("top"))