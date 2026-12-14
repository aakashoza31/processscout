import sand3d as s3d

SQUARE_HALF_WIDTH = 17.46
PLATE_THICKNESS = 5.16
FRONT_RADIUS = 14.68
FRONT_LENGTH = 12.7
BACK_RADIUS = 14.2875
BACK_LENGTH = 19.05

plate = s3d.box("Plate", 2 * SQUARE_HALF_WIDTH, 2 * SQUARE_HALF_WIDTH, PLATE_THICKNESS)
front_boss = s3d.at(s3d.cylinder("Front boss", 2 * FRONT_RADIUS, FRONT_LENGTH), z=PLATE_THICKNESS)
back_boss = s3d.at(s3d.cylinder("Back boss", 2 * BACK_RADIUS, BACK_LENGTH), z=-BACK_LENGTH)
s3d.join(plate, front_boss, back_boss)