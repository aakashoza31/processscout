import sand3d as s3d

PLATE_WIDTH = 200.0
PLATE_LENGTH = 200.0
PLATE_THICKNESS = 15.0
ROD_RADIUS = 2.165
ROD_OFFSET = 91.25
ROD_EXTENSION = 25.4
ROD_SEGMENT_COUNT = 48

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS)
rod_length = PLATE_LENGTH + 2 * ROD_EXTENSION
rod = s3d.at(s3d.cylinder("Rod", 2 * ROD_RADIUS, rod_length), x=ROD_OFFSET, y=rod_length / 2, z=PLATE_THICKNESS / 2, rx=90)
other_rod = s3d.at(s3d.copy(rod), x=-ROD_OFFSET)
s3d.join(plate, rod, other_rod)