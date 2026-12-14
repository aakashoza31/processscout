import sand3d as s3d

OUTER_WIDTH = 50.0
OUTER_HEIGHT = 40.0
WALL_HEIGHT = 20.0
WALL_THICKNESS = 1.0
FLOOR_THICKNESS = 1.0
CORNER_PAD_SIZE = 5.0
HOLE_RADIUS = 1.5
HOLE_DEPTH = 10.0

inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
inner_height = OUTER_HEIGHT - 2 * WALL_THICKNESS
corner_offset = WALL_THICKNESS + CORNER_PAD_SIZE / 2
corner_x = OUTER_WIDTH / 2 - corner_offset
corner_y = OUTER_HEIGHT / 2 - corner_offset

tray = s3d.box("tray", OUTER_WIDTH, OUTER_HEIGHT, WALL_HEIGHT)
s3d.pocket(tray, s3d.rect(inner_width, inner_height), depth=WALL_HEIGHT - FLOOR_THICKNESS, on=tray.face("top"))
pads = s3d.at(s3d.box("corner pads", CORNER_PAD_SIZE, CORNER_PAD_SIZE, WALL_HEIGHT - FLOOR_THICKNESS), on=s3d.grid(2, 2, 2 * corner_x, 2 * corner_y), x=0, y=0, z=FLOOR_THICKNESS)
s3d.join(tray, pads)
s3d.hole(tray, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.grid(2, 2, 2 * corner_x, 2 * corner_y).move(z=WALL_HEIGHT))