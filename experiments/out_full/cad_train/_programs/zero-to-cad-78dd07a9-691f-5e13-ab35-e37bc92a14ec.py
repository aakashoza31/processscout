import sand3d as s3d

INNER_DIAMETER = 30.0
OUTER_DIAMETER = 70.0
THICKNESS = 12.0
TAB_WIDTH = 15.0
SLOT_WIDTH = 6.0
SLOT_DEPTH = 8.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 30.0

outer = s3d.tube("retainer", OUTER_DIAMETER + 2 * TAB_WIDTH, INNER_DIAMETER, THICKNESS)
retainer = s3d.at(outer, rx=90, y=THICKNESS / 2, z=(OUTER_DIAMETER + 2 * TAB_WIDTH) / 2)
slots = s3d.box("slot", SLOT_WIDTH, THICKNESS, SLOT_DEPTH)
slots = s3d.at(slots, x=OUTER_DIAMETER / 2 - SLOT_DEPTH / 2, y=0, z=(OUTER_DIAMETER + 2 * TAB_WIDTH) / 2 + SLOT_DEPTH / 2)
other_slot = s3d.transform(s3d.copy(slots), mirror="x")
s3d.cut(retainer, slots, other_slot)
hole_tool = s3d.cylinder("mount_hole", MOUNT_HOLE_DIAMETER, THICKNESS + SLOT_DEPTH)
hole_tool = s3d.at(hole_tool, rx=90, x=(OUTER_DIAMETER + TAB_WIDTH) / 2, y=0, z=(OUTER_DIAMETER + 2 * TAB_WIDTH) / 2)
s3d.cut(retainer, hole_tool)
s3d.chamfer(retainer, CHAMFER_SIZE, angle=30)