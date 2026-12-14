import sand3d as s3d
PLATE_LENGTH = 609.6
PLATE_WIDTH = PLATE_LENGTH
PLATE_THICKNESS = 3.175
plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
plate = s3d.at(plate, z=0, anchor="bottom")