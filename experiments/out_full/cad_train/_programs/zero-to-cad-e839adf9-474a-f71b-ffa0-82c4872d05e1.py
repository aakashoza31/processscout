import sand3d as s3d

WIDTH = 80.0
DEPTH = 80.0
BASE_HEIGHT = 8.0
FLANGE_RADIUS = 20.0
FLANGE_HEIGHT = 4.0
WALL_THICKNESS = 4.0
CHAMFER = 0.8
HOLE_DIAMETER = 4.0
COUNTERBORE_DIA = 6.0
COUNTERBORE_DEPTH = 2.0
PATTERN_OFFSET = 30.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 40.0
SLOT_OFFSET = 25.0

base = s3d.extrude("Base", s3d.rect(WIDTH, DEPTH, chamfer=CHAMFER), BASE_HEIGHT)
flange = s3d.at(s3d.cylinder("Flange", 2 * FLANGE_RADIUS, FLANGE_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, flange)
slot_tool = s3d.extrude("Slot tool", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), BASE_HEIGHT)
s3d.cut(base, s3d.at(slot_tool, on=s3d.grid(2, 1, 2 * SLOT_OFFSET)))
hole_frames = s3d.grid(2, 2, 2 * PATTERN_OFFSET, 2 * PATTERN_OFFSET).move(z=BASE_HEIGHT)
s3d.hole(base, HOLE_DIAMETER, on=hole_frames, cbore=(COUNTERBORE_DIA, COUNTERBORE_DEPTH))