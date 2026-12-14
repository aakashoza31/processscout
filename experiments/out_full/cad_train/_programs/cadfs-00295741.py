import sand3d as s3d

PLATE_WIDTH = 440.0
PLATE_HEIGHT = 402.0
THICKNESS = 10.0
OPENING_WIDTH = 175.0
OPENING_HEIGHT = 156.0
OPENING_RADIUS = 20.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), THICKNESS)
openings = s3d.extrude("Opening tool", s3d.rect(OPENING_WIDTH, OPENING_HEIGHT, r=OPENING_RADIUS), THICKNESS + 2)
openings = s3d.at(openings, z=-1, on=s3d.grid(2, 2, 205.0, 186.0))
s3d.cut(plate, openings)
