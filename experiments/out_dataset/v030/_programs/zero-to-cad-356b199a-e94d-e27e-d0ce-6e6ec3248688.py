import sand3d as s3d
LEG_LENGTH = 80.0
LEG_WIDTH = 30.0
THICKNESS = 8.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 4.0
SET_SCREW_DIA = 4.0
SET_SCREW_HEAD_DIA = 7.0
SET_SCREW_HEAD_DEPTH = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 15.0
CHAMFER = 1.0
FILLET = 0.5
body = s3d.extrude("L_bracket", s3d.poly([(-15, -15), (15, -15), (15, -7), (-7, -7), (-7, 15), (-15, 15)]), LEG_LENGTH)
s3d.hole(body, MOUNT_HOLE_DIA, depth=THICKNESS, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(y=-11, z=32.5).turn(rx=90))
s3d.hole(body, MOUNT_HOLE_DIA, depth=THICKNESS, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(x=-11, z=32.5).turn(ry=90))