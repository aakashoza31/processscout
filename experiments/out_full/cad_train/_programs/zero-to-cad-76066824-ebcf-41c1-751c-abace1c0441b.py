import sand3d as s3d

WIDTH = 80.0
DEPTH = 60.0
HEIGHT = 10.0
SOCKET_WIDTH = 40.0
SOCKET_DEPTH = 30.0
CAVITY_DEPTH = 8.0
BOSS_DIA = 20.0
BOSS_HEIGHT = 6.0
HOLE_DIA = 5.0
CSK_DIA = 10.0
CSK_ANGLE = 90.0
CHAMFER = 0.8
FILLET = 2.0

plate = s3d.extrude("mount_socket", s3d.rect(WIDTH, DEPTH), HEIGHT)
s3d.chamfer(plate, CHAMFER, edges="bottom")
s3d.hole(plate, HOLE_DIA, csk=(CSK_DIA, CSK_ANGLE))