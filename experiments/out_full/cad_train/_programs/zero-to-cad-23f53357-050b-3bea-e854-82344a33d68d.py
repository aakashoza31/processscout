import sand3d as s3d

RAIL_LENGTH = 100.0
RAIL_WIDTH = 40.0
RAIL_HEIGHT = 15.0
CORNER_FILLET = 2.0
EDGE_CHAMFER = 0.5
GROOVE_DEPTH = 5.0
GROOVE_WIDTH = 12.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 10.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = 3.0
RIB_SPACING = 20.0

rail = s3d.extrude("Rail", s3d.rect(RAIL_LENGTH, RAIL_WIDTH, r=CORNER_FILLET), RAIL_HEIGHT)
s3d.pocket(rail, s3d.rect(RAIL_LENGTH, GROOVE_WIDTH), depth=GROOVE_DEPTH, on=rail.face("top"))
s3d.chamfer(rail, EDGE_CHAMFER, edges="top")
s3d.hole(rail, HOLE_DIAMETER, on=s3d.grid(2, 2, RAIL_LENGTH - 2 * HOLE_OFFSET, RAIL_WIDTH - 2 * HOLE_OFFSET))
ribs = s3d.at(s3d.box("Ribs", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING, on=s3d.Frame((0, RAIL_WIDTH / 2 + RIB_THICKNESS / 2, 0))))
ribs_other = s3d.at(s3d.box("RibsOther", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING, on=s3d.Frame((0, -(RAIL_WIDTH / 2 + RIB_THICKNESS / 2), 0))))
s3d.join(rail, ribs, ribs_other)