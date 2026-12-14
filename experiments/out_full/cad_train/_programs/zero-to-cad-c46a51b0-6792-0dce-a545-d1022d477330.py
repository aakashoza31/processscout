import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_DEPTH = 60.0
OUTER_HEIGHT = 20.0
TOP_CHAMFER = 2.0

part = s3d.extrude("Part", s3d.rect(OUTER_WIDTH, OUTER_DEPTH), OUTER_HEIGHT)
s3d.chamfer(part, TOP_CHAMFER, edges="top")