import sand3d as s3d
OUTER_WIDTH = 40
OUTER_DEPTH = 30
INNER_WIDTH = 34
INNER_DEPTH = 24
HEIGHT = 15

socket = s3d.extrude("socket", s3d.rect(OUTER_WIDTH, OUTER_DEPTH), HEIGHT)
s3d.pocket(socket, s3d.rect(INNER_WIDTH, INNER_DEPTH), depth=HEIGHT, on=socket.face("top"))