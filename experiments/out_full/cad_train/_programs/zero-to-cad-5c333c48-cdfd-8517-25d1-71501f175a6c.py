import sand3d as s3d

WIDTH = 80.0
HEIGHT = 60.0
THICKNESS = 3.0
CUT_OFFSET = 5.0
CUT_DEPTH = 30.0
CHAMFER = 0.5
TAB_WIDTH = 12.0
TAB_LENGTH = 15.0
HOLE_DIAMETER = 4.0

opening_width = WIDTH - 2 * CUT_OFFSET
opening_height = HEIGHT - CUT_DEPTH
opening_y = -(HEIGHT / 2 - opening_height / 2 - CUT_OFFSET)
plate = s3d.box("WallMountGuard", WIDTH, HEIGHT, THICKNESS)
opening = s3d.at(s3d.box("opening", opening_width, opening_height, THICKNESS + 0.1), y=opening_y, z=-0.05)
plate = s3d.cut(plate, opening)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, WIDTH - TAB_WIDTH, HEIGHT - TAB_LENGTH))
s3d.chamfer(plate, CHAMFER, edges="bottom")