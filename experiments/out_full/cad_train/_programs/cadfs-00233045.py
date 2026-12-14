import sand3d as s3d

LOWER_RADIUS = 6.75
MAIN_RADIUS = 9.0
LOWER_LENGTH = 15.0
MAIN_LENGTH = 30.0
PLATE_LENGTH = 50.0
PLATE_WIDTH = 17.5
PLATE_THICKNESS = 6.0
HOLE_RADIUS = 1.6
HOLE_OFFSET = 17.0
JUNCTION_FILLET = 3.0

body = s3d.at(s3d.cylinder("body", 2 * MAIN_RADIUS, MAIN_LENGTH), z=LOWER_LENGTH)
stem = s3d.cylinder("stem", 2 * LOWER_RADIUS, LOWER_LENGTH)
s3d.join(body, stem)
plate = s3d.at(s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), z=LOWER_LENGTH + MAIN_LENGTH - PLATE_THICKNESS)
s3d.join(body, plate)
s3d.hole(body, 2 * HOLE_RADIUS, on=s3d.grid(2, 1, 2 * HOLE_OFFSET))
s3d.fillet(body, JUNCTION_FILLET, edges="bottom")