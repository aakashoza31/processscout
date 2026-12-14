import sand3d as s3d
OUTER_DIA = 80.0
INNER_DIA = 40.0
WALL_THICKNESS = 5.0
BLOCK_HEIGHT = 30.0
RIB_THICKNESS = 4.0
RIB_WIDTH = 10.0
RIB_COUNT = 6
COUNTERBORE_DIA = 20.0
COUNTERBORE_DEPTH = 15.0
CHAMFER_DIST = 2.0

base = s3d.cylinder("base", OUTER_DIA, BLOCK_HEIGHT)
s3d.hole(base, OUTER_DIA - 2 * WALL_THICKNESS, depth=BLOCK_HEIGHT - WALL_THICKNESS, on=base.face("top"))
s3d.chamfer(base, CHAMFER_DIST, angle=30)
rib = s3d.extrude("rib", s3d.rect(RIB_THICKNESS, RIB_WIDTH), BLOCK_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, INNER_DIA / 2 + RIB_THICKNESS / 2))
s3d.join(base, ribs)