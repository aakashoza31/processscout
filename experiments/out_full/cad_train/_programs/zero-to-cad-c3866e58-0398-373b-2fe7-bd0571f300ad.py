import sand3d as s3d

LENGTH = 79.99
WIDTH = 30
THICKNESS = 12
HOLE_D = 4
CSK_D = 8
CSK_ANGLE = 90

body = s3d.extrude("capsule plate", s3d.slot(LENGTH, WIDTH), THICKNESS)
s3d.hole(body, HOLE_D, on=(0, 17), csk=(CSK_D, CSK_ANGLE))
s3d.chamfer(body, 0.8, edges="top")