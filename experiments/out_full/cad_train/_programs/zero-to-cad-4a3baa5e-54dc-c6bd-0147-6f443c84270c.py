import sand3d as s3d
BODY_DIAMETER = 60.0
BODY_HEIGHT = 25.0
WALL_THICKNESS = 3.0
GRIP_WIDTH = 10.0
GRIP_DEPTH = 5.0
CAP_RADIUS = 30.0
CAP_SPHERICAL_HEIGHT = 12.0
FILLET_RADIUS = 2.0
SET_SCREW_DIAMETER = 4.0
SET_SCREW_DEPTH = 10.0
SET_SCREW_OFFSET = 20.0
body = s3d.cylinder("Body", BODY_DIAMETER, BODY_HEIGHT)
s3d.fillet(body, FILLET_RADIUS, edges="bottom")
body = s3d.at(body, x=3.25)
grip = s3d.at(s3d.box("Grip", GRIP_WIDTH, GRIP_DEPTH, WALL_THICKNESS), x=-28.25, y=BODY_HEIGHT / 2)
s3d.join(body, grip)
cap = s3d.revolve("Cap", [(0, 25), (24.5, 25.5), (26.46, 27), (28.3, 30), (29.39, 33), (29.8, 35), (29.394, 37), (0, 37)])
cap = s3d.at(cap, x=3.25)
s3d.hole(cap, SET_SCREW_DIAMETER, on=(23.25, 0, 37), depth=SET_SCREW_DEPTH)
s3d.join(body, cap)