import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
THICKNESS = 10.0
GROOVE_WIDTH = 3.0
GROOVE_DEPTH = 4.0
CLEARANCE_HOLE_DIAMETER = 6.5
TAB_WIDTH = 6.0
TAB_HEIGHT = 8.0
TAB_THICKNESS = 2.0
CHAMFER = 1.0
HOLE_ANGLE_1 = 0.0
HOLE_ANGLE_2 = 180.0
TAB_ANGLE_1 = 90.0
TAB_ANGLE_2 = 270.0
MID_RADIUS = (OUTER_DIAMETER / 2 + INNER_DIAMETER / 2) / 2
seal = s3d.tube("Seal", OUTER_DIAMETER, INNER_DIAMETER, THICKNESS)
s3d.pocket(seal, s3d.circle(2 * (INNER_DIAMETER / 2 + GROOVE_WIDTH)), depth=GROOVE_DEPTH, on=seal.face("top"))
s3d.hole(seal, CLEARANCE_HOLE_DIAMETER, on=s3d.ring(2, MID_RADIUS, start=HOLE_ANGLE_1))
tabs = s3d.extrude("Lid fixer tab", s3d.rect(TAB_WIDTH, TAB_HEIGHT), TAB_THICKNESS)
s3d.chamfer(tabs, CHAMFER, edges="top")
tabs = s3d.at(tabs, on=s3d.ring(2, MID_RADIUS, start=TAB_ANGLE_1), z=THICKNESS)
s3d.join(seal, tabs)