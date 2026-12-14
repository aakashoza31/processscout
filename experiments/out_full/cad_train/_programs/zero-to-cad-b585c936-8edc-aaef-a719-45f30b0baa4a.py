import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BASE_THICKNESS = 4.0
GUIDE_HEIGHT = 12.0
WALL_THICKNESS = 2.0
VENT_WIDTH = 10.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING_X = 30.0
MOUNT_HOLE_SPACING_Y = 20.0
MOUNT_ROWS = 2
MOUNT_COLS = 2
CHAMFER_DIST = 0.5

bracket = s3d.extrude("Bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH), BASE_THICKNESS, both=True)
walls = s3d.at(s3d.extrude("Walls", s3d.rect(BRACKET_LENGTH, WALL_THICKNESS), GUIDE_HEIGHT), y=BRACKET_WIDTH / 2 - WALL_THICKNESS / 2, z=BASE_THICKNESS - GUIDE_HEIGHT / 2)
other_wall = s3d.transform(s3d.copy(walls), mirror="y")
s3d.join(bracket, walls, other_wall)
s3d.hole(bracket, MOUNT_HOLE_DIA, on=s3d.grid(MOUNT_COLS, MOUNT_ROWS, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))
s3d.chamfer(bracket, CHAMFER_DIST)