import sand3d as s3d

BASE_WIDTH = 80.0
BASE_HEIGHT = 50.0
BASE_THICKNESS = 5.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 2.0
SLOT_SPACING = 5.0
NUM_SLOTS = 5
BOSS_DIAMETER = 20.0
BOSS_RECESS_DEPTH = 2.5
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_MARGIN = 6.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 8.0
RIB_SPACING = 10.0
EDGE_CHAMFER = 0.8

base = s3d.at(s3d.box("base", BASE_WIDTH, BASE_HEIGHT, BASE_THICKNESS), z=RIB_HEIGHT)
slot_tool = s3d.at(s3d.extrude("slot_tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BASE_THICKNESS + RIB_HEIGHT + EDGE_CHAMFER), z=0)
s3d.cut(base, s3d.at(slot_tool, on=s3d.grid(1, NUM_SLOTS, SLOT_WIDTH + SLOT_SPACING)))
s3d.pocket(base, s3d.circle(BOSS_DIAMETER), depth=BOSS_RECESS_DEPTH)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, BASE_WIDTH - 2 * MOUNT_HOLE_MARGIN, BASE_HEIGHT - 2 * MOUNT_HOLE_MARGIN))
rib_count = 7
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, BASE_HEIGHT - 2 * MOUNT_HOLE_MARGIN, RIB_HEIGHT + EDGE_CHAMFER / 1000), on=s3d.grid(rib_count, 1, RIB_SPACING).move(x=1), z=0)
s3d.join(base, ribs)
s3d.chamfer(base, EDGE_CHAMFER, angle=30)