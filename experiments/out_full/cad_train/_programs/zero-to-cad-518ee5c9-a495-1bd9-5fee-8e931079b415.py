import sand3d as s3d

OUTER_WIDTH = 80
OUTER_DEPTH = 60
HEIGHT = 30
WALL_THICKNESS = 5
SOCKET_WIDTH = 50
SOCKET_DEPTH = 40
RIM_CHAMFER = 2
RIB_WIDTH = 8
RIB_HEIGHT = 25
THREAD_DIA = 4

body = s3d.extrude("XMountSocket", s3d.rect(OUTER_WIDTH, OUTER_DEPTH), HEIGHT)
s3d.chamfer(body, RIM_CHAMFER, edges="side")
s3d.hole(body, THREAD_DIA, on=s3d.Frame((0, 0, HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1)))