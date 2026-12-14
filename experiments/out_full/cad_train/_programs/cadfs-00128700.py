import sand3d as s3d

BODY_WIDTH = 10
BODY_HEIGHT = 20
BODY_DEPTH = 10
BACK_THICKNESS = 0.01
OPENING_WIDTH = 8
OPENING_HEIGHT = 18

body = s3d.box("Body", BODY_WIDTH, BODY_DEPTH, BODY_HEIGHT)
cavity = s3d.box("Cavity cutter", OPENING_WIDTH, BODY_DEPTH - BACK_THICKNESS, OPENING_HEIGHT)
cavity = s3d.at(cavity, y=-BACK_THICKNESS / 2, z=1)
s3d.cut(body, cavity)
