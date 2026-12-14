import sand3d as s3d

PLATE_LENGTH = 60.0
PLATE_WIDTH = 9.0
PLATE_DEPTH = 3.0
HOLE_RADIUS = 2.0
HOLE_SPACING = 7.0
HOLE_COUNT = 5
ROD_RADIUS = 1.5
ROD_LENGTH = 9.0

part = s3d.box("Part", PLATE_LENGTH, PLATE_WIDTH, PLATE_DEPTH)
s3d.hole(part, 2 * HOLE_RADIUS, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING))
rod = s3d.cylinder("Rod", 2 * ROD_RADIUS, ROD_LENGTH)
left_rod = s3d.at(s3d.copy(rod), x=-PLATE_LENGTH / 2, z=PLATE_DEPTH / 2, ry=-90)
right_rod = s3d.at(rod, x=PLATE_LENGTH / 2, z=PLATE_DEPTH / 2, ry=90)
s3d.join(part, left_rod, right_rod)
