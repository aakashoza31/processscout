import sand3d as s3d
PLATE_WIDTH = 400.0
PLATE_HEIGHT = 400.0
PLATE_CORNER_RADIUS = 50.0
PLATE_THICKNESS = 20.0
RAIL_WIDTH = 40.0
RAIL_HEIGHT = 40.0
RAIL_CORNER_RADIUS = 10.0
RAIL_LENGTH = 380.0
RAIL_X_OFFSET = 140.0
RAIL_Y_OFFSET = 137.0
plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=PLATE_CORNER_RADIUS), PLATE_THICKNESS)
rail_profile = s3d.rect(RAIL_WIDTH, RAIL_HEIGHT, r=RAIL_CORNER_RADIUS)
rail_tool = s3d.extrude("Rail", rail_profile, RAIL_LENGTH)
rails = s3d.at(rail_tool, on=s3d.grid(2, 2, 2 * RAIL_X_OFFSET, 2 * RAIL_Y_OFFSET), z=-RAIL_LENGTH)
s3d.join(plate, rails)
s3d.transform(plate, z=PLATE_THICKNESS + RAIL_LENGTH)