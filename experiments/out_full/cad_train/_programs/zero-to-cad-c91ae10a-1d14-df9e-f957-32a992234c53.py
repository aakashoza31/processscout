import sand3d as s3d

CAP_DIAMETER = 60.0
CAP_HEIGHT = 20.0
WALL_THICKNESS = 3.0
BASE_THICKNESS = 5.0
POCKET_WIDTH = 30.0
POCKET_LENGTH = 20.0
POCKET_DEPTH = 4.0
FILLET_RADIUS = 0.2
CHAMFER_DISTANCE = 0.5
MOUNTING_HOLE_DIA = 4.0
MOUNTING_HOLE_OFFSET = 20.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 8.0
RIB_SPACING_X = 20.0
RIB_SPACING_Y = 20.0
RIB_ROWS = 3
RIB_COLS = 2

TOTAL_HEIGHT = CAP_HEIGHT + BASE_THICKNESS
INNER_RADIUS = CAP_DIAMETER / 2 - WALL_THICKNESS
INNER_HEIGHT = TOTAL_HEIGHT - 2 * WALL_THICKNESS

body = s3d.cylinder("Cap", CAP_DIAMETER, TOTAL_HEIGHT)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top", angle=30)
interior = s3d.at(s3d.cylinder("Interior", INNER_RADIUS * 2, INNER_HEIGHT), z=WALL_THICKNESS)
s3d.cut(body, interior)
s3d.pocket(body, s3d.rect(POCKET_WIDTH, POCKET_LENGTH, r=FILLET_RADIUS), depth=POCKET_DEPTH, on=body.face("bottom"))
s3d.hole(body, MOUNTING_HOLE_DIA, depth=TOTAL_HEIGHT, on=s3d.ring(4, MOUNTING_HOLE_OFFSET, start=0, angle=360))
ribs = s3d.at(s3d.box("Interior rib", RIB_THICKNESS, RIB_HEIGHT, RIB_HEIGHT), x=-RIB_SPACING_X/2, y=-RIB_SPACING_Y, z=TOTAL_HEIGHT-RIB_HEIGHT)
rib2 = s3d.at(s3d.copy(ribs), y=0)
rib3 = s3d.at(s3d.copy(ribs), y=RIB_SPACING_Y)
rib4 = s3d.at(s3d.copy(ribs), x=RIB_SPACING_X/2, y=-RIB_SPACING_Y)
rib5 = s3d.at(s3d.copy(ribs), x=RIB_SPACING_X/2, y=0)
rib6 = s3d.at(s3d.copy(ribs), x=RIB_SPACING_X/2, y=RIB_SPACING_Y)
s3d.join(body, ribs, rib2, rib3, rib4, rib5, rib6)