import sand3d as s3d

BODY_HALF_LENGTH = 72.5
BODY_HALF_WIDTH = 35.0
WALL = 5.0
CORNER_RADIUS = 15.0
FLANGE_HALF_LENGTH = 92.5
FLANGE_HALF_WIDTH = 55.0
FLANGE_CORNER_RADIUS = 35.0
FLANGE_THICKNESS = 5.0
BODY_HEIGHT = 125.0
OFFSET = 25.0
TRANSITION_CHAMFER = 10.0

body = s3d.extrude("body", s3d.rect(2 * BODY_HALF_LENGTH, 2 * BODY_HALF_WIDTH, r=CORNER_RADIUS), BODY_HEIGHT)
body = s3d.at(body, z=OFFSET)
s3d.hole(body, 0) if False else None
inner = s3d.extrude("inner", s3d.rect(2 * (BODY_HALF_LENGTH - WALL), 2 * (BODY_HALF_WIDTH - WALL), r=CORNER_RADIUS - WALL), BODY_HEIGHT + 2)
inner = s3d.at(inner, z=OFFSET - 1)
s3d.cut(body, inner)
flange = s3d.extrude("flange", s3d.rect(2 * FLANGE_HALF_LENGTH, 2 * FLANGE_HALF_WIDTH, r=FLANGE_CORNER_RADIUS), FLANGE_THICKNESS)
flange = s3d.at(flange, z=OFFSET - FLANGE_THICKNESS)
assembly = s3d.join(flange, body)
s3d.chamfer(assembly, TRANSITION_CHAMFER, edges="top", angle=45)
