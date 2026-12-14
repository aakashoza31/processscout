import sand3d as s3d

OUTER_DIA = 80.0
PULLEY_WIDTH = 20.0
WALL_THICKNESS = 4.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 3.0
RIB_COUNT = 12
CENTRAL_BORE_DIA = 20.0
CHAMFER_DIST = 1.0

body = s3d.at(s3d.cylinder("pulley", OUTER_DIA, PULLEY_WIDTH), z=PULLEY_WIDTH / 2)
cavity = s3d.at(s3d.cylinder("cavity", OUTER_DIA - 2 * WALL_THICKNESS, PULLEY_WIDTH - 2 * WALL_THICKNESS), z=PULLEY_WIDTH / 2 + WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, CENTRAL_BORE_DIA, depth=2 * WALL_THICKNESS, on=body.face("bottom"))
rib = s3d.extrude("rib", s3d.rect(RIB_HEIGHT, RIB_WIDTH), PULLEY_WIDTH)
s3d.chamfer(rib, CHAMFER_DIST, edges="bottom")
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, OUTER_DIA / 2 - WALL_THICKNESS / 2), z=0)
s3d.join(body, ribs)
