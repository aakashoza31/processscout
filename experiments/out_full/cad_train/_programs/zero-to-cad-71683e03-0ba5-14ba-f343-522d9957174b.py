import sand3d as s3d

CAP_OUTER_DIA = 70.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 4.0
GASKET_DIA = 50.0
GASKET_THICKNESS = 2.0
CHAMFER_DIST = 1.5
SCREW_HOLE_DIA = 5.0
SCREW_HOLE_OFFSET = 20.0
SCREW_HOLE_DEPTH = 30.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 5.0
VENT_SLOT_LEN = 12.0
VENT_SLOT_WIDTH = 2.0
VENT_SLOT_OFFSET = 10.0

body = s3d.cylinder("Cap", CAP_OUTER_DIA, CAP_HEIGHT)
s3d.chamfer(body, CHAMFER_DIST, edges="top")
# The source cavity is enclosed, leaving a bottom and a top of wall thickness.
cavity = s3d.at(s3d.cylinder("Interior cavity", CAP_OUTER_DIA - 2 * WALL_THICKNESS, CAP_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.pocket(body, s3d.circle(GASKET_DIA + 1.0), depth=GASKET_THICKNESS, on=body.face("top"))
s3d.hole(body, SCREW_HOLE_DIA, depth=SCREW_HOLE_DEPTH, on=s3d.grid(2, 1, 2 * SCREW_HOLE_OFFSET))
vents = s3d.at(s3d.extrude("Vent cutter", s3d.rect(VENT_SLOT_LEN, VENT_SLOT_WIDTH), CAP_HEIGHT / 2 + WALL_THICKNESS + 1.0), on=s3d.grid(2, 1, 2 * VENT_SLOT_OFFSET).move(y=CAP_HEIGHT / 2), z=CAP_HEIGHT - (CAP_HEIGHT / 2 + WALL_THICKNESS + 1.0))
s3d.cut(body, vents)
ribs = s3d.at(s3d.box("Gasket support rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), z=WALL_THICKNESS)
rib2 = s3d.at(s3d.copy(ribs), z=WALL_THICKNESS + RIB_HEIGHT)
s3d.join(body, ribs, rib2)