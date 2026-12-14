import sand3d as s3d

KNOB_WIDTH = 50
KNOB_HEIGHT = 20
WALL_THICKNESS = 2
GROOVE_WIDTH = 5
GROOVE_DEPTH = 3
GROOVE_LENGTH = 30
FILLET_RADIUS = 4
CHAMFER_DISTANCE = 0.5
CENTRAL_HOLE_DIA = 8
SIDE_CHAMFER = 0.2

body = s3d.extrude("Knob", s3d.rect(KNOB_WIDTH, KNOB_WIDTH, r=FILLET_RADIUS), KNOB_HEIGHT)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top", angle=45)
s3d.hole(body, CENTRAL_HOLE_DIA)
groove = s3d.box("side groove cutter", GROOVE_DEPTH + WALL_THICKNESS, GROOVE_LENGTH, GROOVE_WIDTH)
groove = s3d.at(groove, x=KNOB_WIDTH / 2 - GROOVE_DEPTH / 2, y=0, z=KNOB_HEIGHT / 2 - GROOVE_WIDTH / 2)
s3d.cut(body, groove)
s3d.chamfer(body, SIDE_CHAMFER, edges="all", angle=45)