import sand3d as s3d

PLATE_LENGTH = 120
PLATE_HEIGHT = 100
PLATE_THICKNESS = 1.5
EXTRUSION_OFFSET = 25
HOLE_RADIUS = 2
HOLE_Y = 50.5

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_HEIGHT), PLATE_THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=[(-54, 0), (-14, 0), (14, 0), (54, 0)])
s3d.at(plate, z=EXTRUSION_OFFSET)