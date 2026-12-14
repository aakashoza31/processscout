import sand3d as s3d

FLANGE_DIAMETER = 80.0
FLANGE_THICKNESS = 10.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 12.0
CENTRAL_BOSS_DIAMETER = 20.0
CENTRAL_BOSS_HEIGHT = 6.0
HOLE_DIAMETER = 2.0
HOLE_COUNT = 6
HOLE_RADIUS = 30.0
CHAMFER_SIZE = 0.5
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0

base = s3d.at(s3d.cylinder("Base flange", FLANGE_DIAMETER, FLANGE_THICKNESS), x=0.0493)
boss = s3d.at(s3d.cylinder("Central boss", CENTRAL_BOSS_DIAMETER, CENTRAL_BOSS_HEIGHT), x=0.0493, z=FLANGE_THICKNESS)
rib = s3d.cylinder("Ring rib", FLANGE_DIAMETER + 2 * RIB_WIDTH, RIB_HEIGHT)
inner = s3d.cylinder("Ring inner cutter", FLANGE_DIAMETER, RIB_HEIGHT + 4 * CHAMFER_SIZE)
rib = s3d.cut(rib, inner)
rib = s3d.at(rib, x=0.0493, z=FLANGE_THICKNESS + CENTRAL_BOSS_HEIGHT)
slot = s3d.box("Slot cutter", SLOT_LENGTH, SLOT_WIDTH, RIB_HEIGHT + 4 * CHAMFER_SIZE)
slot = s3d.at(slot, x=FLANGE_DIAMETER / 2 + RIB_WIDTH / 2 + 0.0493, z=FLANGE_THICKNESS + CENTRAL_BOSS_HEIGHT - CHAMFER_SIZE * 2)
rib = s3d.cut(rib, slot)
part = s3d.merge(base, boss, rib)
s3d.hole(part, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_RADIUS).move(x=0.0493))
s3d.chamfer(part, CHAMFER_SIZE, angle=1, edges="all")