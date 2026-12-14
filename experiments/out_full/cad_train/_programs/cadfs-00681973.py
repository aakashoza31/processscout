import sand3d as s3d
SIDE = 50.8
STEP = 25.4
HOLE_DIAMETER = 25.4
HOLE_X = -24.35
HOLE_Y = 24.52
body = s3d.box("Body", SIDE, SIDE, SIDE)
body = s3d.at(body, x=-SIDE/2, y=SIDE/2, z=-SIDE/2)
raised = s3d.box("RaisedSection", STEP, STEP, STEP)
raised = s3d.at(raised, x=-SIDE+STEP/2, y=SIDE-STEP/2, z=SIDE/2)
s3d.join(body, raised)
s3d.hole(body, HOLE_DIAMETER, on=(HOLE_X, HOLE_Y))