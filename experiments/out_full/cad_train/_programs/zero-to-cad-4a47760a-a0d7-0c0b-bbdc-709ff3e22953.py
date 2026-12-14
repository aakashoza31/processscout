import sand3d as s3d

BRACKET_WIDTH = 80.0
BRACKET_HEIGHT = 60.0
PLATE_THICKNESS = 6.0
ARM_THICKNESS = 8.0
LATCH_EXTENSION = 20.0
LATCH_THICKNESS = 4.0
HOLE_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 9.0
COUNTERSINK_DEPTH = 2.0
FILLET_RADIUS = 2.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 12.0
MOUNT_SPACING = 40.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = LATCH_EXTENSION - 5.0

half_width = BRACKET_WIDTH / 2
arm_span = half_width - ARM_THICKNESS / 2
arm_height = BRACKET_HEIGHT - PLATE_THICKNESS
hole_center_z = BRACKET_HEIGHT / 2
latch_center_x = half_width - ARM_THICKNESS
latch_center_z = BRACKET_HEIGHT - PLATE_THICKNESS / 2
rib_start_z = BRACKET_HEIGHT - PLATE_THICKNESS - RIB_HEIGHT
rib_span = arm_span - RIB_THICKNESS

bracket = s3d.box("bracket", BRACKET_WIDTH, PLATE_THICKNESS, BRACKET_HEIGHT)
s3d.fillet(bracket, FILLET_RADIUS, edges="side")
arm = s3d.box("arm", arm_span, ARM_THICKNESS, arm_height)
arm = s3d.at(arm, x=-arm_span / 2, y=ARM_THICKNESS / 2)
arm2 = s3d.transform(s3d.copy(arm), mirror="x")
s3d.join(bracket, arm, arm2)

latch = s3d.box("latch", LATCH_EXTENSION, PLATE_THICKNESS, LATCH_THICKNESS)
latch = s3d.at(latch, x=latch_center_x, y=PLATE_THICKNESS / 2, z=latch_center_z-LATCH_THICKNESS/2)
s3d.join(bracket, latch)

rib = s3d.box("rib", rib_span, RIB_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, x=-(rib_span/2 + ARM_THICKNESS/2), y=-ARM_THICKNESS/2 + RIB_THICKNESS/2, z=rib_start_z)
rib2 = s3d.transform(s3d.copy(rib), mirror="x")
s3d.join(bracket, rib, rib2)

front = s3d.Frame((0, -PLATE_THICKNESS/2, hole_center_z), normal=(0, -1, 0), up=(0, 0, 1))
hole_frames = s3d.grid(2, 1, MOUNT_SPACING, on=front)
s3d.hole(bracket, HOLE_DIAMETER, on=hole_frames, csk=(COUNTERSINK_DIAMETER, 90))

slot = s3d.box("latch slot", PLATE_THICKNESS + ARM_THICKNESS, SLOT_LENGTH, SLOT_WIDTH)
slot = s3d.at(slot, x=half_width + PLATE_THICKNESS/2, y=PLATE_THICKNESS/2, z=latch_center_z-SLOT_WIDTH/2)
s3d.cut(bracket, slot)
