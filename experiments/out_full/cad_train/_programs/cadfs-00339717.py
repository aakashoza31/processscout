import sand3d as s3d

PLATE_LENGTH = 50.0
PLATE_WIDTH = 12.5
PLATE_THICKNESS = 0.5
END_RADIUS = 5.0
EDGE_RADIUS = 0.25
TEXT_SIZE = 10.57
TEXT_HEIGHT = 1.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=END_RADIUS), PLATE_THICKNESS)
s3d.chamfer(plate, EDGE_RADIUS, angle=30)
lettering = s3d.extrude("DNA", s3d.text("DNA", TEXT_SIZE), TEXT_HEIGHT, both=True)
lettering = s3d.at(lettering, z=PLATE_THICKNESS + TEXT_HEIGHT / 2)
s3d.join(plate, lettering)