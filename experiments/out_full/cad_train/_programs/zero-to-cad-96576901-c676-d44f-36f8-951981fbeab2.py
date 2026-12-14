import sand3d as s3d

CAP_RADIUS = 30.0
CAP_LENGTH = 20.0
HOLE_DIAMETER = 6.0
COUNTERBORE_DIAMETER = 10.0
COUNTERBORE_DEPTH = 4.0
HOLE_COUNT = 8
CHAMFER_SIZE = 1.0
BOSS_RADIUS_FACTOR = 0.3
BOSS_HEIGHT_FACTOR = 0.5
RIB_WIDTH = 5.0
RIB_THICKNESS = 3.0
SLOT_WIDTH = 8.0
SLOT_HEIGHT = 12.0

boss_radius = CAP_RADIUS * BOSS_RADIUS_FACTOR
boss_height = CAP_LENGTH * BOSS_HEIGHT_FACTOR
hole_radius = CAP_RADIUS * 0.6

cap = s3d.cylinder("cap", CAP_RADIUS * 2, CAP_LENGTH - CHAMFER_SIZE)
rim = s3d.at(s3d.cone("rim", CAP_RADIUS * 2, CHAMFER_SIZE, d2=(CAP_RADIUS - CHAMFER_SIZE) * 2), z=CAP_LENGTH - CHAMFER_SIZE)
s3d.join(cap, rim)
boss = s3d.cylinder("boss", boss_radius * 2, boss_height)
s3d.join(cap, boss)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, CAP_LENGTH, RIB_THICKNESS), x=CAP_RADIUS - RIB_WIDTH / 2, z=(CAP_LENGTH - RIB_THICKNESS) / 2)
s3d.join(cap, rib)
slot = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_HEIGHT, RIB_THICKNESS), x=CAP_RADIUS, z=(CAP_LENGTH - SLOT_HEIGHT) / 2 + RIB_THICKNESS / 2)
s3d.cut(cap, slot)
s3d.hole(cap, HOLE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), on=s3d.ring(HOLE_COUNT, hole_radius).move(z=CAP_LENGTH))