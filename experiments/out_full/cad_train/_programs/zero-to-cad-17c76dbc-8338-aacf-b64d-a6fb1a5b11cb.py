import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
COUPLER_THICKNESS = 15.0
GEAR_POCKET_DIAMETER = 30.0
GEAR_CHAMFER = 1.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = (OUTER_DIAMETER - INNER_DIAMETER) / 2 - 5.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 30.0
RIB_THICKNESS = 3.0
RIB_WIDTH = 6.0
RIB_SPACING = 15.0
BOSS_DIAMETER = INNER_DIAMETER / 2

base = s3d.extrude("Coupler", s3d.circle(OUTER_DIAMETER), COUPLER_THICKNESS)
s3d.chamfer(base, GEAR_CHAMFER, edges="top", angle=45)
slot_tool = s3d.box("SlotCutter", SLOT_WIDTH, SLOT_LENGTH, COUPLER_THICKNESS + 2.0)
slots = s3d.at(slot_tool, on=s3d.ring(4, INNER_DIAMETER / 2 + SLOT_LENGTH / 2), z=-1.0)
s3d.cut(base, slots)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * MOUNT_HOLE_OFFSET))
first_rib_x = INNER_DIAMETER / 2 - RIB_THICKNESS / 2
rib_tool = s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, COUPLER_THICKNESS)
ribs = s3d.at(rib_tool, on=s3d.grid(1, 3, 0, RIB_SPACING).move(x=first_rib_x))
s3d.join(base, ribs)
