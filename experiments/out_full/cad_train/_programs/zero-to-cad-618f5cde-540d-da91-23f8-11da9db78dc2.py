import sand3d as s3d
JAW_WIDTH = 80.0
JAW_HEIGHT = 30.0
JAW_THICKNESS = 10.0
SLOT_WIDTH = 20.0
SLOT_HEIGHT = 6.0
SLOT_POSITION_Y = JAW_HEIGHT / 2 - 3.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 12.0
POCKET_DEPTH = 4.0
HOLE_DIAMETER = 6.0
HOLE_ROWS = 2
HOLE_COLS = 3
HOLE_SPACING_X = 22.0
HOLE_SPACING_Y = 14.0
HOLE_OFFSET_X = 15.0
HOLE_OFFSET_Y = 6.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 8.0
RIB_SPACING = 12.0
RIB_COUNT = 3
RIB_DEPTH = JAW_THICKNESS / 2
jaw = s3d.box('Jaw', JAW_WIDTH, JAW_HEIGHT, JAW_THICKNESS)
back = s3d.Frame((0, -JAW_HEIGHT / 2, JAW_THICKNESS / 2), normal=(0, -1, 0), up=(0, 0, 1))
front = s3d.Frame((0, JAW_HEIGHT / 2, JAW_THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.pocket(jaw, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=back)
s3d.hole(jaw, HOLE_DIAMETER, depth=JAW_HEIGHT, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y, on=back).move(x=HOLE_OFFSET_X, y=HOLE_OFFSET_Y))
for rib_index in range(RIB_COUNT):
    rib_x = -JAW_WIDTH / 2 + RIB_SPACING * (rib_index + 1)
    s3d.pocket(jaw, s3d.rect(RIB_WIDTH, RIB_HEIGHT), depth=RIB_DEPTH, on=back.move(x=rib_x))
    s3d.pocket(jaw, s3d.rect(RIB_WIDTH, RIB_HEIGHT), depth=RIB_DEPTH, on=front.move(x=rib_x))