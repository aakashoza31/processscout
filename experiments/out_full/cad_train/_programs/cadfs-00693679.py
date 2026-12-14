import sand3d as s3d

PLATE_RADIUS = 25
PLATE_DEPTH = 5
PLATE_OFFSET = 25
HOLE_CENTER_Y = -4.44
HOLE_CENTER_Z = 19.1
HOLE_RADIUS = 3.52
TEXT_SIZE = 8
TEXT_Y = -10
TEXT_Z = -4
CUTTER_DEPTH = PLATE_DEPTH + 2

plate = s3d.cylinder("Plate", PLATE_RADIUS * 2, PLATE_DEPTH)
plate = s3d.transform(plate, x=-PLATE_DEPTH / 2, z=PLATE_RADIUS - PLATE_DEPTH / 2, ry=90)
hole_frame = s3d.Frame((0, HOLE_CENTER_Y, PLATE_RADIUS + HOLE_CENTER_Z - PLATE_DEPTH / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(plate, HOLE_RADIUS * 2, on=hole_frame)
text_frame = s3d.Frame((0, TEXT_Y, PLATE_RADIUS + TEXT_Z - PLATE_DEPTH / 2), normal=(1, 0, 0), up=(0, 0, 1))
lettering = s3d.extrude("Text cutter", s3d.text("Beau", TEXT_SIZE), CUTTER_DEPTH, on=text_frame)
lettering = s3d.at(lettering, x=-PLATE_DEPTH / 2 - 1)
s3d.cut(plate, lettering)