import sand3d as s3d

WIDTH = 45
LENGTH = 500
EXTRUDE_DEPTH = 45
EXTRUDE_OFFSET = 25
CHAMFER_WIDTH = 4

part = s3d.box("Chamfered extrusion", WIDTH, LENGTH, EXTRUDE_DEPTH)
s3d.chamfer(part, CHAMFER_WIDTH, edges="all")