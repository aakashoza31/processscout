import sand3d as s3d

OUTER_DIA = 70
WALL_THK = 5
LENGTH = 60
POCKET_WIDTH = 30
POCKET_HEIGHT = 20
POCKET_DEPTH = 40
HOLE_DIA = 15
HOLE_DEPTH = 35
FILLET_RADIUS = 3
RIB_THK = 3
RIB_HEIGHT = 12
RIB_COUNT = 4

body = s3d.at(s3d.cylinder("body", OUTER_DIA, LENGTH), z=WALL_THK * 6)
cavity = s3d.at(s3d.cylinder("cavity", OUTER_DIA - 2 * WALL_THK, LENGTH - 2 * WALL_THK), z=LENGTH / 2 + WALL_THK)
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIA, depth=HOLE_DEPTH + 2 * WALL_THK, on=s3d.Frame((0, 0, LENGTH + WALL_THK * 6)))
pocket = s3d.box("pocket cutter", POCKET_DEPTH, POCKET_WIDTH, POCKET_HEIGHT)
pocket = s3d.fillet(pocket, FILLET_RADIUS)
pocket = s3d.at(pocket, x=OUTER_DIA / 2 - WALL_THK - POCKET_DEPTH / 2, z=LENGTH - POCKET_HEIGHT / 2)
s3d.cut(body, pocket)
rib = s3d.box("rib", RIB_THK, RIB_HEIGHT, LENGTH)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, OUTER_DIA / 2 - WALL_THK / 2))
s3d.join(body, ribs)