import sand3d as s3d
PLATE_LENGTH = 100.0
PLATE_WIDTH = 30.0
PLATE_HEIGHT = 2.0
PLATE_Z = 25.0
CORNER_RADIUS = 5.0
TEXT_SIZE = 24.0
TEXT_HEIGHT = 1.0
TEXT_OVERLAP = 0.1
plate = s3d.extrude("Plate", s3d.poly([(-45, -15), (45, -15), (50, -10), (50, 15), (-50, 15), (-50, -10)], fillet=CORNER_RADIUS), PLATE_HEIGHT)
text = s3d.extrude("Food", s3d.text("Food", TEXT_SIZE), TEXT_HEIGHT)
text = s3d.at(text, z=PLATE_HEIGHT - TEXT_OVERLAP)
s3d.join(plate, text)