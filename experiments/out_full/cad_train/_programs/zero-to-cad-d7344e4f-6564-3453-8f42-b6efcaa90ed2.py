import sand3d as s3d

BASE_WIDTH = 60.0
BASE_DEPTH = 30.0
SPACER_THICKNESS = 10.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 8.0
SLOT_WIDTH = 20.0
SLOT_HEIGHT = 6.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 0.5
RIB_THICKNESS = 3.0
RIB_WIDTH = 10.0
RIB_HEIGHT = SPACER_THICKNESS

base = s3d.box("Spacer", BASE_WIDTH, BASE_DEPTH, SPACER_THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="bottom")
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")
boss = s3d.at(s3d.cylinder("Central boss", BOSS_DIAMETER, BOSS_HEIGHT), z=SPACER_THICKNESS)
s3d.join(base, boss)
slot_depth = BASE_DEPTH / 2 + 0.01
slot = s3d.at(s3d.box("Side slot cutter", slot_depth, SLOT_WIDTH, SLOT_HEIGHT), x=BASE_WIDTH / 2 - slot_depth / 2, z=(SPACER_THICKNESS - SLOT_HEIGHT) / 2)
s3d.cut(base, slot)
rib_overlap = CHAMFER_DISTANCE / 1000
rib_depth = RIB_HEIGHT + rib_overlap
rib = s3d.at(s3d.box("Back rib", RIB_WIDTH, rib_depth, RIB_THICKNESS), y=BASE_DEPTH / 2 + RIB_HEIGHT / 2 - rib_overlap / 2, z=(SPACER_THICKNESS - RIB_THICKNESS) / 2)
s3d.join(base, rib)