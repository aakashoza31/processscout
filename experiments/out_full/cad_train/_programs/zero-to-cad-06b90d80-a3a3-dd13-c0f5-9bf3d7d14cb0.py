import sand3d as s3d

PLATE_WIDTH = 80
PLATE_HEIGHT = 50
PLATE_THICKNESS = 4
HOLE_DIAMETER = 20
FILLET_RADIUS = 0.5
plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER)
s3d.fillet(plate, FILLET_RADIUS, edges="hole")