import sand3d as s3d

FLANGE_LENGTH = 80.0
FLANGE_WIDTH = 60.0
FLANGE_THICKNESS = 8.0
GROOVE_OFFSET = 5.0
GROOVE_DEPTH = 2.0
CHAMFER_DISTANCE = 1.0
INNER_CHAMFER = 0.5
HOLE_DIAMETER = 2.0
HOLE_DEPTH = 5.0
HOLE_ROWS = 3
HOLE_COLS = 4
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 3.0
RIB_OFFSET = 10.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 4.0
CORNER_HOLE_DIAMETER = 5.0
CORNER_HOLE_DEPTH = FLANGE_THICKNESS
CORNER_OFFSET = 10.0

base = s3d.box("Flange", FLANGE_LENGTH, FLANGE_WIDTH, FLANGE_THICKNESS)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="all", angle=30.0)
s3d.pocket(base, s3d.rect(FLANGE_LENGTH - 2 * GROOVE_OFFSET, FLANGE_WIDTH - 2 * GROOVE_OFFSET), depth=GROOVE_DEPTH, on=base.face("top"))

boss = s3d.at(s3d.cylinder("Central boss", BOSS_DIAMETER, BOSS_HEIGHT), z=FLANGE_THICKNESS)
s3d.join(base, boss)

rib_top_y = FLANGE_WIDTH / 2 - RIB_OFFSET - RIB_THICKNESS / 2
rib_side_x = FLANGE_LENGTH / 2 - RIB_OFFSET - RIB_THICKNESS / 2
rib_top = s3d.at(s3d.box("Top rib", FLANGE_LENGTH - 2 * RIB_OFFSET, RIB_THICKNESS, RIB_HEIGHT), y=rib_top_y, z=FLANGE_THICKNESS / 2)
rib_bottom = s3d.at(s3d.box("Bottom rib", FLANGE_LENGTH - 2 * RIB_OFFSET, RIB_THICKNESS, RIB_HEIGHT), y=-rib_top_y, z=FLANGE_THICKNESS / 2)
rib_left = s3d.at(s3d.box("Left rib", RIB_THICKNESS, FLANGE_WIDTH - 2 * RIB_OFFSET, RIB_HEIGHT), x=-rib_side_x, z=FLANGE_THICKNESS / 2)
rib_right = s3d.at(s3d.box("Right rib", RIB_THICKNESS, FLANGE_WIDTH - 2 * RIB_OFFSET, RIB_HEIGHT), x=rib_side_x, z=FLANGE_THICKNESS / 2)
s3d.join(base, [rib_top, rib_bottom, rib_left, rib_right])

corner_frames = s3d.grid(2, 2, FLANGE_LENGTH - 2 * CORNER_OFFSET, FLANGE_WIDTH - 2 * CORNER_OFFSET)
s3d.hole(base, CORNER_HOLE_DIAMETER, depth=CORNER_HOLE_DEPTH, on=corner_frames)
hole_frames = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=hole_frames)