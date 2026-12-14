import sand3d as s3d

BRACKET_WIDTH = 60.0
BRACKET_HEIGHT = 40.0
BRACKET_THICKNESS = 6.0
VENT_ROWS = 3
VENT_COLS = 5
VENT_DIAMETER = 6.0
VENT_SPACING_X = 8.0
VENT_SPACING_Y = 8.0
VENT_FILLET = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 5.0
TAPPED_HOLE_DIAMETER = 5.0
TAPPED_HOLE_DEPTH = 4.0
TAPPED_HOLE_SPACING = 12.0
TAPPED_HOLE_COUNT = 3
CHAMFER = 0.5
RIB_HEIGHT = 3.0
RIB_THICKNESS = 2.0

plate = s3d.at(s3d.box("Bracket", BRACKET_WIDTH, BRACKET_HEIGHT, BRACKET_THICKNESS), y=30)
s3d.hole(plate, VENT_DIAMETER, on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING_X, VENT_SPACING_Y).move(y=30))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=[(-BRACKET_WIDTH / 2 + MOUNT_HOLE_OFFSET, 30), (BRACKET_WIDTH / 2 - MOUNT_HOLE_OFFSET, 30)])
square_tool = s3d.at(s3d.box("Tapped pocket tool", TAPPED_HOLE_DIAMETER, TAPPED_HOLE_DIAMETER, TAPPED_HOLE_DEPTH + CHAMFER), z=BRACKET_THICKNESS - TAPPED_HOLE_DEPTH)
square_tool = s3d.at(square_tool, on=s3d.grid(TAPPED_HOLE_COUNT, 1, TAPPED_HOLE_SPACING).move(y=30))
s3d.cut(plate, square_tool)
rib_profile = s3d.poly([(0, 0), (RIB_THICKNESS, 0), (RIB_THICKNESS / 2, RIB_HEIGHT)])
rib_a = s3d.extrude("Rib A", rib_profile, BRACKET_WIDTH, on=s3d.Frame((0, 50, 0), normal=(0, -1, 0), up=(0, 0, 1)))
rib_b = s3d.extrude("Rib B", rib_profile, BRACKET_WIDTH, on=s3d.Frame((0, 10, 0), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.join(plate, rib_a, rib_b)
