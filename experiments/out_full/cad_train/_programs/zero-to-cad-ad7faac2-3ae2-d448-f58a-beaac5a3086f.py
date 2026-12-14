import sand3d as s3d

RAIL_LENGTH = 100.0
RAIL_HEIGHT = 30.0
RAIL_THICKNESS = 15.0
KEYWAY_WIDTH = 8.0
KEYWAY_DEPTH = 5.0
FILLET_RADIUS = 1.5
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 5.0
RIB_THICKNESS = 4.0
RIB_SPACING = 12.0

rail = s3d.extrude("Rail", s3d.rect(RAIL_HEIGHT, RAIL_THICKNESS), RAIL_LENGTH)
s3d.fillet(rail, FILLET_RADIUS, edges="bottom")
s3d.chamfer(rail, CHAMFER_SIZE, edges="side")
s3d.pocket(rail, s3d.rect(KEYWAY_WIDTH, KEYWAY_DEPTH), depth=KEYWAY_DEPTH, on=rail.face("top"))
s3d.hole(rail, HOLE_DIAMETER, on=s3d.grid(2, 1, RAIL_HEIGHT - 2 * HOLE_OFFSET))