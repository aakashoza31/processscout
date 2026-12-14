import sand3d as s3d

CHUTE_LEN = 80.0
CHUTE_WID = 45.0
CHUTE_HGT = 30.0
WALL_THK = 2.0
TOP_FILLET = 3.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 4.0
RIB_SPACING = 8.0
HOLE_DIAM = 5.0

chute = s3d.extrude("Chute", s3d.rect(CHUTE_LEN, CHUTE_WID, r=TOP_FILLET), CHUTE_HGT)
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(CHUTE_LEN - 2 * WALL_THK, CHUTE_WID - 2 * WALL_THK, r=TOP_FILLET), CHUTE_HGT), z=WALL_THK)
s3d.cut(chute, cavity)
end_hole = s3d.at(s3d.cylinder("End hole tool", HOLE_DIAM, CHUTE_LEN + 2 * WALL_THK), z=CHUTE_HGT / 2, ry=90)
s3d.cut(chute, end_hole)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=WALL_THK)
ribs = s3d.at(ribs, on=s3d.grid(5, 1, RIB_SPACING))
s3d.join(chute, ribs)
