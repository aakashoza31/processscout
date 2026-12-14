import sand3d as s3d

BRACKET_LENGTH = 80.0
OUTER_RADIUS = 15.0
INNER_RADIUS = 5.0
FLANGE_WIDTH = 40.0
FLANGE_HEIGHT = 20.0
FLANGE_THICKNESS = 6.0
HOLE_CLEARANCE = 6.5
CBORE_DIAMETER = 7.5
CBORE_DEPTH = 2.0
HOLE_OFFSET = 10.0
HOLE_SPACING = 30.0
GROOVE_LENGTH = 60.0
GROOVE_WIDTH = 10.0
GROOVE_DEPTH = 5.0
CHAMFER_DISTANCE = 2.0

body = s3d.cylinder("bracket body", OUTER_RADIUS * 2, BRACKET_LENGTH)
s3d.hole(body, INNER_RADIUS * 2)
flange = s3d.at(s3d.box("top flange", FLANGE_WIDTH, FLANGE_HEIGHT, FLANGE_THICKNESS), z=BRACKET_LENGTH)
s3d.join(body, flange)
s3d.hole(body, HOLE_CLEARANCE, on=s3d.grid(2, 1, HOLE_OFFSET * 2), depth=FLANGE_THICKNESS * 2, cbore=(CBORE_DIAMETER, CBORE_DEPTH))
groove_profile = s3d.poly([(-GROOVE_WIDTH / 2, 0), (GROOVE_WIDTH / 2, 0), (0, -GROOVE_DEPTH)])
groove = s3d.extrude("longitudinal triangular groove cutter", groove_profile, GROOVE_LENGTH)
groove = s3d.at(groove, x=OUTER_RADIUS, z=0)
s3d.cut(body, groove)