import sand3d as s3d

PLATE_LENGTH = 160.0
PLATE_WIDTH = 3.0
PLATE_DEPTH = 60.0
NOTCH_RADIUS = 4.56
SEGMENT_COUNT = 96

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_DEPTH)
s3d.hole(plate, NOTCH_RADIUS * 2, on=s3d.Frame((-PLATE_LENGTH / 2, 0, 0), normal=(0, 1, 0)))