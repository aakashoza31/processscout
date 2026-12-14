import sand3d as s3d

BRACKET_WIDTH = 80.0
BRACKET_HEIGHT = 50.0
BRACKET_THICKNESS = 8.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 60.0
MOUNT_HOLE_CLEARANCE = 6.0
MOUNT_HOLE_CBORE_DIA = 8.0
MOUNT_HOLE_CBORE_DEPTH = 2.0
HOLE_PATTERN_ROWS = 2
HOLE_PATTERN_COLS = 2
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
CHAMFER_DIST = 1.0

plate = s3d.extrude("Bracket", s3d.rect(BRACKET_WIDTH, BRACKET_HEIGHT), BRACKET_THICKNESS)
s3d.chamfer(plate, CHAMFER_DIST, edges="all")
plate = s3d.transform(plate, rx=90, y=BRACKET_THICKNESS / 2, z=BRACKET_HEIGHT / 2)
slot_tool = s3d.extrude("slot tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BRACKET_THICKNESS * 2, both=True)
slot_tool = s3d.at(slot_tool, rx=90, z=BRACKET_HEIGHT / 2)
s3d.cut(plate, slot_tool)
hole_frames = s3d.grid(HOLE_PATTERN_COLS, HOLE_PATTERN_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y, on=s3d.Frame((-40, -BRACKET_THICKNESS / 2, BRACKET_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.hole(plate, MOUNT_HOLE_CLEARANCE, on=hole_frames, cbore=(MOUNT_HOLE_CBORE_DIA, MOUNT_HOLE_CBORE_DEPTH))