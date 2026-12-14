import sand3d as s3d
OUTER_WIDTH = 60.0
OUTER_HEIGHT = 60.0
LENGTH = 30.0
WALL_THICKNESS = 5.0
INNER_DIAMETER = 20.0
FILLET_RADIUS = 4.0
SLOT_WIDTH = 4.0
SLOT_DEPTH = WALL_THICKNESS - 1.0
NUM_SLOTS = 6
MARGIN = 10.0
SLOT_SPACING = (OUTER_HEIGHT - 2 * MARGIN) / (NUM_SLOTS - 1)
HOLE_DEPTH = LENGTH + WALL_THICKNESS
SLOT_CLEARANCE = WALL_THICKNESS
SLOT_CENTER_OFFSET = OUTER_WIDTH / 2 - SLOT_DEPTH / 2
base = s3d.extrude("Base", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=FILLET_RADIUS), LENGTH)
s3d.hole(base, INNER_DIAMETER, depth=HOLE_DEPTH)
frames = s3d.grid(1, NUM_SLOTS, py=SLOT_SPACING)
right_tool = s3d.box("right slot tool", SLOT_DEPTH + SLOT_CLEARANCE, LENGTH, SLOT_DEPTH)
right_tools = s3d.at(right_tool, on=frames, x=SLOT_CENTER_OFFSET, z=LENGTH / 2)
left_tool = s3d.box("left slot tool", SLOT_DEPTH + SLOT_CLEARANCE, LENGTH, SLOT_DEPTH)
left_tools = s3d.at(left_tool, on=frames, x=-SLOT_CENTER_OFFSET, z=LENGTH / 2)
s3d.cut(base, right_tools, left_tools)