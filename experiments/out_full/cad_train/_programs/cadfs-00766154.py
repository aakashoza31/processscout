import sand3d as s3d

WIDTH = 27.8
LENGTH = 77.4
THICKNESS = 6.0
CORNER_RADIUS = 5.0
HOLE_RADIUS = 10.9
HOLE_SPACING = 24.8
EDGE_FILLET = 1.0

plate = s3d.extrude("Plate", s3d.rect(WIDTH, LENGTH, r=CORNER_RADIUS), THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(1, 3, 0, HOLE_SPACING))
s3d.fillet(plate, EDGE_FILLET, edges="top bottom")