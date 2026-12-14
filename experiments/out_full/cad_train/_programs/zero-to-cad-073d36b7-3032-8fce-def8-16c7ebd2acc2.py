import sand3d as s3d

PLATE_LEN = 100.0
PLATE_WID = 80.0
PLATE_THK = 8.0
BOSS_DIA = 30.0
BOSS_HT = 20.0
TOP_FILLET = 5.0
CS_HOLE_DIA = 12.0
CS_ANGLE = 82.0
MOUNT_HOLE_DIA = 5.0
EDGE_CLEARANCE = 10.0
RIB_W = 4.0
RIB_H = 4.0
RIB_SPACING = 20.0

plate = s3d.at(s3d.box("plate", PLATE_LEN, PLATE_WID, PLATE_THK), z=PLATE_THK / 2)
boss = s3d.cylinder("boss", BOSS_DIA, BOSS_HT)
s3d.fillet(boss, TOP_FILLET, edges="top")
boss = s3d.at(boss, z=PLATE_THK)
s3d.join(plate, boss)
s3d.hole(plate, CS_HOLE_DIA, on=[(-PLATE_LEN / 2 + EDGE_CLEARANCE, 0), (PLATE_LEN / 2 - EDGE_CLEARANCE, 0)])
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, PLATE_LEN - 2 * EDGE_CLEARANCE, PLATE_WID - 2 * EDGE_CLEARANCE))
ribs = s3d.at(s3d.box("rib", RIB_W, PLATE_WID - 2 * EDGE_CLEARANCE, RIB_H), on=s3d.grid(4, 1, RIB_SPACING))
s3d.join(plate, ribs)