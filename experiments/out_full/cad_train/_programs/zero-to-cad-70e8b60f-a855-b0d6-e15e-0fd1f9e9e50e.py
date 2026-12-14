import sand3d as s3d

OUTER_DIA = 80.0
CAP_LEN = 60.0
WALL_THK = 5.0
CORNER_FILLET = 1.0
HOLE_DIA = 6.0
HOLE_CNT = 4
HOLE_OFFSET_RADIUS = OUTER_DIA / 2 - WALL_THK / 2
BOSS_DIA = 30.0
BOSS_H = 20.0
BEARING_SEAT_DIA = 25.0
BEARING_SEAT_DEPTH = 8.0
SLOT_WIDTH = 12.0
SLOT_LEN = 30.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 15.0
RIB_THK = 3.0

cap = s3d.cylinder("cap", OUTER_DIA, CAP_LEN)
inside = s3d.cylinder("inside", OUTER_DIA - 2 * WALL_THK, CAP_LEN - WALL_THK)
s3d.cut(cap, inside)
boss = s3d.cylinder("boss", BOSS_DIA, BOSS_H)
s3d.join(cap, boss)
s3d.hole(cap, BEARING_SEAT_DIA, depth=BEARING_SEAT_DEPTH, on=s3d.Frame((0, 0, BOSS_H)))
s3d.hole(cap, HOLE_DIA, on=s3d.ring(HOLE_CNT, HOLE_OFFSET_RADIUS, on=s3d.Frame((0, 0, CAP_LEN))))
slot = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_LEN, WALL_THK + WALL_THK), z=CAP_LEN * 0.4 - WALL_THK)
s3d.cut(cap, slot)
rib_x = OUTER_DIA / 2 - RIB_WIDTH / 2
rib1 = s3d.at(s3d.box("rib one", RIB_WIDTH, RIB_HEIGHT, RIB_THK), x=rib_x)
rib2 = s3d.at(s3d.box("rib two", RIB_WIDTH, RIB_HEIGHT, RIB_THK), x=-rib_x)
s3d.join(cap, rib1, rib2)
s3d.chamfer(cap, 0.3, angle=30)