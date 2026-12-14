import sand3d as s3d

OUTER_DIAMETER = 80.0
BASE_THICKNESS = 8.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
CUTOUT_WIDTH = 5.0
CUTOUT_DEPTH = 15.0
NUM_CUTOUTS = 6
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.8
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 20.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = BASE_THICKNESS

base = s3d.cylinder("base", OUTER_DIAMETER, BASE_THICKNESS)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.chamfer(boss, CHAMFER_DISTANCE, edges="top", angle=45)
s3d.join(base, boss)
slot_tool = s3d.at(s3d.box("slot", CUTOUT_DEPTH, CUTOUT_WIDTH, BASE_THICKNESS + BOSS_HEIGHT + 2.0), z=-1)
slots = s3d.at(slot_tool, on=s3d.ring(NUM_CUTOUTS, OUTER_DIAMETER / 2 - CUTOUT_DEPTH / 2))
s3d.cut(base, slots)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_OFFSET))
s3d.fillet(base, FILLET_RADIUS, edges="slot.side")