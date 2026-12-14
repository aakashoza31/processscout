import sand3d as s3d

OVERALL_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 4.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 8.0
POCKET_DIAMETER = 20.0
POCKET_DEPTH = 5.0
FILLET_RADIUS = 2.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
SLOT_WIDTH = 6.0
SLOT_DEPTH = 2.0
SLOT_HEIGHT = 15.0

cap = s3d.cylinder("Cap", OVERALL_DIAMETER, CAP_HEIGHT)
cavity = s3d.at(s3d.cylinder("Inner cavity", OVERALL_DIAMETER - 2 * WALL_THICKNESS, CAP_HEIGHT - BOSS_HEIGHT), z=0)
s3d.cut(cap, cavity)
s3d.hole(cap, BOSS_DIAMETER, depth=BOSS_HEIGHT, on=(0, 0, CAP_HEIGHT - BOSS_HEIGHT))
s3d.fillet(cap, FILLET_RADIUS, edges="top")
rib = s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(6, OVERALL_DIAMETER / 2 - RIB_THICKNESS / 2), z=0)
s3d.join(cap, ribs)
slot = s3d.box("Assembly slot", SLOT_DEPTH, SLOT_WIDTH, SLOT_HEIGHT)
slot = s3d.at(slot, x=OVERALL_DIAMETER / 2 - WALL_THICKNESS / 2, z=CAP_HEIGHT / 2)
s3d.cut(cap, slot)