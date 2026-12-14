import sand3d as s3d

OUTER_DIAMETER = 80.0
CENTRAL_BORE_DIAMETER = 20.0
DISC_THICKNESS = 5.0
GROOVE_WIDTH = 2.0
GROOVE_DEPTH = 1.5
BEVEL_DISTANCE = 0.5
RIB_THICKNESS = 1.0
RIB_WIDTH = 6.0
RIB_LENGTH = 30.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 6.0
TAB_THICKNESS = 2.0
SET_SCREW_DIAMETER = 3.0
SET_SCREW_HEAD_DIAMETER = 5.5
SET_SCREW_HEAD_DEPTH = 1.5
SET_SCREW_OFFSET = 5.0

base = s3d.at(s3d.cylinder("parametric_disc", OUTER_DIAMETER, DISC_THICKNESS), x=-2.5)
s3d.chamfer(base, BEVEL_DISTANCE, edges="top bottom", angle=30)
s3d.hole(base, CENTRAL_BORE_DIAMETER)
groove = s3d.extrude("groove cutter", s3d.circle(CENTRAL_BORE_DIAMETER + 2 * GROOVE_WIDTH), GROOVE_DEPTH)
s3d.cut(groove, s3d.cylinder("groove core", CENTRAL_BORE_DIAMETER, GROOVE_DEPTH))
groove = s3d.at(groove, x=-2.5, z=DISC_THICKNESS - GROOVE_DEPTH)
s3d.cut(base, groove)
rib = s3d.at(s3d.box("underside rib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS), x=CENTRAL_BORE_DIAMETER / 2 + RIB_WIDTH / 2 + 2 - 2.5)
s3d.join(base, rib)
tab = s3d.at(s3d.box("handling tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT), x=OUTER_DIAMETER / 2 - TAB_THICKNESS / 2 - 2.5, z=DISC_THICKNESS / 2)
s3d.join(base, tab)
s3d.hole(base, SET_SCREW_DIAMETER, on=[s3d.Frame((OUTER_DIAMETER / 2 - SET_SCREW_OFFSET - 2.5, 0, 0))], csk=(SET_SCREW_HEAD_DIAMETER, 82))