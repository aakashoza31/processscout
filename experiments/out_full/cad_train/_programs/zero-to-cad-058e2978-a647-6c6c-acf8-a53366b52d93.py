import sand3d as s3d
BASE_LENGTH = 60.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 8.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 12.0
BOSS_FILLET_RADIUS = 2.0
THREAD_HOLE_DIAMETER = 4.0
THREAD_HOLE_DEPTH = 10.0
THREAD_HOLE_CHAMFER = 0.5
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0
SLOT_OFFSET = 12.0
MOUNTING_HOLE_DIAMETER = 3.0
MOUNTING_HOLE_SPACING = 30.0
EDGE_CHAMFER = 1.0
RIB_WIDTH = 5.0
RIB_LENGTH = 50.0
RIB_HEIGHT = 2.0
RIB_SPACING = 20.0
base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=BASE_THICKNESS)
s3d.fillet(boss, BOSS_FILLET_RADIUS, edges="top")
s3d.join(base, boss)
s3d.hole(base, THREAD_HOLE_DIAMETER, depth=THREAD_HOLE_DEPTH, on=base.face("top"))
slot = s3d.slot(SLOT_LENGTH, SLOT_WIDTH)
s3d.pocket(base, slot, depth=BASE_THICKNESS, on=base.face("top").move(y=SLOT_OFFSET))
s3d.hole(base, MOUNTING_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNTING_HOLE_SPACING))
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), on=s3d.grid(3, 1, RIB_SPACING), z=0)
s3d.join(base, ribs)
s3d.chamfer(base, EDGE_CHAMFER, edges="side", angle=89)
