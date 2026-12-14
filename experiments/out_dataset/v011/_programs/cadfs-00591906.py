import sand3d as s3d

PLATE_WIDTH = 16.0
PLATE_HEIGHT = 27.0
PLATE_THICKNESS = 1.48
HOLE_RADIUS = 1.1
HOLE_X_LEFT = 3.0
HOLE_X_RIGHT = 13.0
HOLE_HEIGHT = 23.75
UPPER_SECTION_HEIGHT = 6.0
UPPER_SECTION_BOTTOM = 21.0
REAR_DEPTH = 10.0
SIDE_INNER_LEFT = 1.704
SIDE_INNER_RIGHT = 14.296
CENTRAL_INNER_LEFT = 5.504
CENTRAL_INNER_RIGHT = 10.496
CENTRAL_DEPTH = 1.85

rear_y_center = (PLATE_THICKNESS + REAR_DEPTH / 2) - (PLATE_THICKNESS + REAR_DEPTH) / 2
plate_y_center = PLATE_THICKNESS / 2 - (PLATE_THICKNESS + REAR_DEPTH) / 2
plate = s3d.at(s3d.box("plate", PLATE_WIDTH, PLATE_THICKNESS, PLATE_HEIGHT), y=plate_y_center)
hole_frames = [s3d.Frame((HOLE_X_LEFT - PLATE_WIDTH / 2, plate_y_center, HOLE_HEIGHT), normal=(0, 1, 0), up=(0, 0, 1)), s3d.Frame((HOLE_X_RIGHT - PLATE_WIDTH / 2, plate_y_center, HOLE_HEIGHT), normal=(0, 1, 0), up=(0, 0, 1))]
s3d.hole(plate, 2 * HOLE_RADIUS, on=hole_frames)
left_wall = s3d.at(s3d.box("left rear wall", SIDE_INNER_LEFT, REAR_DEPTH, UPPER_SECTION_HEIGHT), x=SIDE_INNER_LEFT / 2 - PLATE_WIDTH / 2, y=rear_y_center, z=UPPER_SECTION_BOTTOM)
right_wall_width = PLATE_WIDTH - SIDE_INNER_RIGHT
right_wall = s3d.at(s3d.box("right rear wall", right_wall_width, REAR_DEPTH, UPPER_SECTION_HEIGHT), x=SIDE_INNER_RIGHT + right_wall_width / 2 - PLATE_WIDTH / 2, y=rear_y_center, z=UPPER_SECTION_BOTTOM)
central_width = CENTRAL_INNER_LEFT - SIDE_INNER_LEFT
central_rib = s3d.at(s3d.box("central rib", central_width, CENTRAL_DEPTH, UPPER_SECTION_HEIGHT), x=SIDE_INNER_LEFT + central_width / 2 - PLATE_WIDTH / 2, y=PLATE_THICKNESS / 2 + CENTRAL_DEPTH / 2 - (PLATE_THICKNESS + REAR_DEPTH) / 2, z=UPPER_SECTION_BOTTOM)
s3d.join(plate, left_wall, right_wall, central_rib)