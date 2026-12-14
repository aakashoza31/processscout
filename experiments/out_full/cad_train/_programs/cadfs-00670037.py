import sand3d as s3d
PLATE_WIDTH = 15.0
PLATE_LENGTH = 100.0
PLATE_THICKNESS = 3.5
ROD_RADIUS = 1.0
ROD_SPACING = 3.0
ROD_LENGTH = 25.0
ROD_COUNT = 2
UNION_OVERLAP = 0.1

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS)
rod_depth = ROD_LENGTH + UNION_OVERLAP
rod = s3d.cylinder("Rod", 2 * ROD_RADIUS, rod_depth)
rod = s3d.at(rod, rx=90, y=PLATE_LENGTH / 2 + ROD_LENGTH, z=PLATE_THICKNESS / 2)
rods = s3d.at(rod, on=s3d.grid(ROD_COUNT, 1, 2 * ROD_SPACING))
s3d.join(plate, rods)