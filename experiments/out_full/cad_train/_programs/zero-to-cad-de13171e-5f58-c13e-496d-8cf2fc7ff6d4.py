import sand3d as s3d

WIDTH = 12.0
DEPTH = 12.0
CORNER_RADIUS = 2.0
HEIGHT = 10.0
INNER_FILLET = 0.5
FILLET_RADIUS = 1

socket = s3d.extrude("Socket", s3d.rect(WIDTH, DEPTH, r=FILLET_RADIUS), HEIGHT)
socket = s3d.transform(socket, z=HEIGHT)