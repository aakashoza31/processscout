import sand3d as s3d
OUTER_RADIUS = 30
INNER_RADIUS = 20
SEAT_HEIGHT = 10
BLOCK_LENGTH = 60
BASE_FLANGE_THICKNESS = 5
FILLET_RADIUS = 2
CHAMFER_DISTANCE = 1
HOLE_DIAMETER = 8
HOLE_SPACING = 20
HOLE_OFFSET = 25
RIB_WIDTH = 8
RIB_HEIGHT = 20
RIB_THICKNESS = 3
POCKET_WIDTH = 12
POCKET_DEPTH = 4
POCKET_OFFSET = 10
FLANGE_RADIUS = OUTER_RADIUS + 5

body = s3d.at(s3d.cylinder("bearing block", 2 * OUTER_RADIUS, BLOCK_LENGTH), z=10)
s3d.chamfer(body, CHAMFER_DISTANCE, angle=20)
s3d.hole(body, 2 * INNER_RADIUS, on=body.face("top"), depth=SEAT_HEIGHT)
flange = s3d.at(s3d.cylinder("bottom flange", 2 * FLANGE_RADIUS, BASE_FLANGE_THICKNESS), z=10)
s3d.chamfer(flange, CHAMFER_DISTANCE, angle=20)
s3d.join(body, flange)
s3d.fillet(body, FILLET_RADIUS, edges="top")
rib = s3d.at(s3d.box("reinforcing rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=OUTER_RADIUS + RIB_THICKNESS / 2)
s3d.join(body, rib)
pocket = s3d.at(s3d.box("side pocket", POCKET_DEPTH, POCKET_WIDTH, RIB_HEIGHT), x=OUTER_RADIUS - POCKET_DEPTH / 2, y=POCKET_OFFSET)
s3d.cut(body, pocket)
