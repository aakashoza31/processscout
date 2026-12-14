import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 60.0
THICKNESS = 5.0
CHAMFER_DIST = 0.5
VENT_WIDTH = 40.0
VENT_HEIGHT = 20.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 20.0
SLOT_SPACING = 5.0
NUM_SLOTS_PER_SIDE = 5
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 10.0

plate = s3d.extrude("plate", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, chamfer=CHAMFER_DIST), THICKNESS)
vent_tool = s3d.extrude("vent tool", s3d.ellipse(VENT_WIDTH, VENT_HEIGHT), THICKNESS * 3, both=True)
s3d.cut(plate, vent_tool)
left_frames = s3d.grid(1, NUM_SLOTS_PER_SIDE, 0, SLOT_WIDTH + SLOT_SPACING).move(x=-OUTER_WIDTH / 2 + SLOT_WIDTH / 2)
left_tool = s3d.extrude("left slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS * 3, both=True)
left_slots = s3d.at(left_tool, on=left_frames)
right_frames = s3d.grid(1, NUM_SLOTS_PER_SIDE, 0, SLOT_WIDTH + SLOT_SPACING).move(x=OUTER_WIDTH / 2 - SLOT_WIDTH / 2)
right_tool = s3d.extrude("right slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS * 3, both=True)
right_slots = s3d.at(right_tool, on=right_frames)
s3d.cut(plate, left_slots, right_slots)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, OUTER_WIDTH - 2 * HOLE_OFFSET, OUTER_HEIGHT - 2 * HOLE_OFFSET))