import sand3d as s3d

SIDE_LENGTH = 127.0
DEPTH = 127.0
WALL_THICKNESS = 2.54

body = s3d.extrude("ShelledExtrusion", s3d.rect(SIDE_LENGTH, DEPTH), SIDE_LENGTH)
s3d.shell(body, WALL_THICKNESS, open="top")