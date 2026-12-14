import sand3d as s3d

WIDTH = 80.0
LENGTH = 80.0
THICKNESS = 5.0
PAD_DIAMETER = 30.0
PAD_HEIGHT = 2.0
RIB_OFFSET = 5.0
RIB_HEIGHT = 2.0
VENT_SLOT_WIDTH = 4.0
VENT_SLOT_LENGTH = 12.0
VENT_SLOTS_PER_SIDE = 4
CHAMFER_SIZE = 0.5

vent_spacing = (WIDTH - 2 * RIB_OFFSET - VENT_SLOTS_PER_SIDE * VENT_SLOT_WIDTH) / (VENT_SLOTS_PER_SIDE + 1)
slot_pitch = vent_spacing + VENT_SLOT_WIDTH
cutter_depth = THICKNESS + 2
cutter_bottom = (THICKNESS - VENT_SLOT_LENGTH) / 2
side_offset = WIDTH / 2 - cutter_depth / 2

plate = s3d.box("Mesh", WIDTH, LENGTH, THICKNESS)
rib = s3d.extrude("RaisedRib", s3d.rect(WIDTH - 2 * RIB_OFFSET, LENGTH - 2 * RIB_OFFSET), RIB_HEIGHT)
rib = s3d.chamfer(rib, CHAMFER_SIZE, edges="top", angle=45)
rib = s3d.at(rib, z=THICKNESS)
s3d.join(plate, rib)

horizontal_cutters = s3d.at(s3d.box("VentCutter", VENT_SLOT_WIDTH, cutter_depth, VENT_SLOT_LENGTH), z=cutter_bottom, on=s3d.grid(VENT_SLOTS_PER_SIDE, 1, slot_pitch).move(y=side_offset))
other_horizontal = s3d.at(s3d.box("VentCutter", VENT_SLOT_WIDTH, cutter_depth, VENT_SLOT_LENGTH), z=cutter_bottom, on=s3d.grid(VENT_SLOTS_PER_SIDE, 1, slot_pitch).move(y=-side_offset))
vertical_cutters = s3d.at(s3d.box("VentCutter", cutter_depth, VENT_SLOT_WIDTH, VENT_SLOT_LENGTH), z=cutter_bottom, on=s3d.grid(1, VENT_SLOTS_PER_SIDE, 0, slot_pitch).move(x=side_offset))
other_vertical = s3d.at(s3d.box("VentCutter", cutter_depth, VENT_SLOT_WIDTH, VENT_SLOT_LENGTH), z=cutter_bottom, on=s3d.grid(1, VENT_SLOTS_PER_SIDE, 0, slot_pitch).move(x=-side_offset))
s3d.cut(plate, horizontal_cutters, other_horizontal, vertical_cutters, other_vertical)
