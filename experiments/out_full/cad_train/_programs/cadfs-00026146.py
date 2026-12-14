import sand3d as s3d

PLATE_WIDTH = 75.0
PLATE_HEIGHT = 107.8
PLATE_THICKNESS = 10.0
EDGE_RADIUS = 5.0
HOLE_RADIUS = 1.5

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
s3d.fillet(plate, EDGE_RADIUS, edges="all")
s3d.hole(plate, HOLE_RADIUS * 2, on=[(-32.75, 18.6), (32.75, 18.6), (-15.0, -31.4), (15.0, -31.4)])