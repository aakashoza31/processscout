import sand3d as s3d

BRACKET_WIDTH = 80.0
BRACKET_HEIGHT = 50.0
BRACKET_THICKNESS = 8.0
SLOT_HEIGHT = 30.0
SLOT_WIDTH = 12.0
SLOT_OFFSET_Y = 10.0
THROUGH_HOLE_DIAMETER = 10.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = BRACKET_THICKNESS * 0.6
RIB_SPACING = 15.0
CHAMFER_DISTANCE = 1.0

plate = s3d.box("Bracket", BRACKET_WIDTH, BRACKET_HEIGHT, BRACKET_THICKNESS)
slot = s3d.extrude("Side slot cutter", s3d.rect(BRACKET_THICKNESS * 2, SLOT_WIDTH), SLOT_HEIGHT)
slot = s3d.at(slot, x=BRACKET_WIDTH / 2 - BRACKET_THICKNESS * 1.5, y=SLOT_OFFSET_Y, z=(BRACKET_THICKNESS - SLOT_HEIGHT) / 2)
s3d.cut(plate, slot)
s3d.hole(plate, THROUGH_HOLE_DIAMETER)
rib = s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, RIB_HEIGHT)
rib_count = int((BRACKET_WIDTH - 2 * RIB_SPACING) // RIB_SPACING) + 1
rib_start = -BRACKET_WIDTH / 2 + RIB_SPACING
rib_positions = s3d.grid(rib_count, 1, RIB_SPACING).move(y=-BRACKET_HEIGHT / 2 + 5)
ribs = s3d.at(rib, on=rib_positions, z=0)
s3d.join(plate, ribs)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top")