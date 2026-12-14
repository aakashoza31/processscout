import sand3d as s3d

PLATE_WIDTH = 228.6
PLATE_HEIGHT = 876.3
PLATE_DEPTH = 19.05
PLATE_BOTTOM = 38.1
CORNER_CHAMFER = 12.7
EDGE_FILLET = 19.05

# Rounded hole centres relative to the plate centre; diameters are twice the source radii.
HOLE_CENTRES = [(0.0, 311.15), (33.35, 158.75), (0.0, 6.35), (0.0, -322.26)]
HOLE_DIAMETERS = [180.975, 76.2, 146.05, 158.75]

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_DEPTH)
s3d.chamfer(plate, CORNER_CHAMFER, angle=20.0)
s3d.fillet(plate, EDGE_FILLET, edges=["top", "bottom"])
s3d.hole(plate, HOLE_DIAMETERS[0], on=HOLE_CENTRES[0])
s3d.hole(plate, HOLE_DIAMETERS[1], on=HOLE_CENTRES[1])
s3d.hole(plate, HOLE_DIAMETERS[2], on=HOLE_CENTRES[2])
s3d.hole(plate, HOLE_DIAMETERS[3], on=HOLE_CENTRES[3])