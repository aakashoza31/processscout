import sand3d as s3d

HALF_WIDTH = 12.7
PLATE_THICKNESS = 2.54
FOOT_RADIUS = 0.8255
FOOT_X_OFFSET = 11.46
FOOT_Y_OFFSET = 11.43
FOOT_DEPTH = 1.143

plate = s3d.at(s3d.box("Plate", 2 * HALF_WIDTH, 2 * HALF_WIDTH, PLATE_THICKNESS), z=FOOT_DEPTH)
feet = s3d.at(s3d.cylinder("Foot", 2 * FOOT_RADIUS, FOOT_DEPTH), on=s3d.grid(2, 2, 2 * FOOT_X_OFFSET, 2 * FOOT_Y_OFFSET))
s3d.join(plate, feet)