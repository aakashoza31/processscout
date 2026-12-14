import sand3d as s3d
ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 8.0
RIB_WIDTH_FACTOR = 0.6
RIB_EXTRA = 4.0
RIB_LENGTH_FACTOR = 0.8
PIVOT_HOLE_DIAMETER = 5.0
PIVOT_HOLE_OFFSET = 20.0
CLEARANCE_RADIUS = 3.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 12.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.8

rib_width = ARM_WIDTH * RIB_WIDTH_FACTOR
rib_height = ARM_THICKNESS + RIB_EXTRA
rib_length = ARM_LENGTH * RIB_LENGTH_FACTOR
cutter_depth = ARM_THICKNESS + rib_height
cutter_z = -ARM_THICKNESS / 2
slot_y = ARM_LENGTH / 2 - SLOT_LENGTH / 2 - 5
clearance_y = ARM_LENGTH / 2 - CLEARANCE_RADIUS - 2

lever = s3d.at(s3d.box("Lever", ARM_WIDTH, ARM_LENGTH, ARM_THICKNESS), z=rib_height - ARM_THICKNESS / 2)
slot_tool = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_LENGTH, cutter_depth), y=slot_y, z=cutter_z)
s3d.cut(lever, slot_tool)
s3d.delete(slot_tool)
clearance_tool = s3d.at(s3d.cylinder("Clearance cutter", CLEARANCE_RADIUS * 2, cutter_depth), y=clearance_y, z=cutter_z)
s3d.cut(lever, clearance_tool)
s3d.delete(clearance_tool)
rib = s3d.box("Underside rib", rib_width, rib_length, rib_height)
s3d.join(lever, rib)
s3d.fillet(lever, FILLET_RADIUS, edges="top")
s3d.chamfer(lever, CHAMFER_DISTANCE, edges="bottom")