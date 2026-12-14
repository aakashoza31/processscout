import sand3d as s3d

SIDE = 90.0
CORNER_RADIUS = 20.0
EXTRUSION_DEPTH = 35.0
EXTRUSION_OFFSET = 25.0
CHAMFER_WIDTH = 5.0

solid = s3d.extrude("Rounded chamfered solid", s3d.rect(SIDE, SIDE, r=CORNER_RADIUS), EXTRUSION_DEPTH)
s3d.chamfer(solid, CHAMFER_WIDTH, edges="top")
s3d.at(solid, z=0)