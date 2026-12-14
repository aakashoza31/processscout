import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 50.0
PLATE_THICKNESS = 5.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 3.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0
SLOT_PITCH = 15.0
SLOT_COUNT = 4
BLIND_HOLE_DIAMETER = 10.0
BLIND_HOLE_DEPTH = 3.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 0.8
RIB_THICKNESS = 3.0
RIB_HEIGHT = 2.0

plate = s3d.at(s3d.box("plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS), z=RIB_HEIGHT)
s3d.fillet(plate, FILLET_RADIUS, edges="all")
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=RIB_HEIGHT + PLATE_THICKNESS)
s3d.chamfer(boss, CHAMFER_SIZE)
s3d.join(plate, boss)
slot_tool = s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), BOSS_HEIGHT + CHAMFER_SIZE)
slots = s3d.at(slot_tool, on=s3d.grid(SLOT_COUNT, 1, SLOT_PITCH).move(z=RIB_HEIGHT + PLATE_THICKNESS + BOSS_HEIGHT - BOSS_HEIGHT - CHAMFER_SIZE))
s3d.cut(plate, slots)
s3d.hole(plate, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=plate.face("bottom"))
rib = s3d.box("underside rib", PLATE_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
s3d.join(plate, rib)