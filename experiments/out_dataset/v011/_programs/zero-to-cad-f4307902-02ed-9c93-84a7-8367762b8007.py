import sand3d as s3d

KNOB_DIAMETER = 60.0
KNOB_HEIGHT = 20.0
SKIRT_HEIGHT = 15.0
SKIRT_EXTENSION = 10.0
WALL_THICKNESS = 2.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 12.0
NUM_SLOTS = 6
CHAMFER_SIZE = 0.5
FILLET_RADIUS = 2.0

outer_radius = KNOB_DIAMETER / 2 + SKIRT_EXTENSION
inner_radius = KNOB_DIAMETER / 2 + WALL_THICKNESS
cutter_depth = WALL_THICKNESS + FILLET_RADIUS
cutter_center_radius = outer_radius - cutter_depth / 2

skirt = s3d.tube("Skirt", outer_radius * 2, inner_radius * 2, SKIRT_HEIGHT)
s3d.soften(skirt, FILLET_RADIUS, angle=30)
slot_tool = s3d.box("Slot cutter", cutter_depth, SLOT_WIDTH, SLOT_LENGTH)
slots = s3d.at(slot_tool, on=s3d.ring(NUM_SLOTS, cutter_center_radius), z=SKIRT_HEIGHT / 2)
s3d.cut(skirt, slots)