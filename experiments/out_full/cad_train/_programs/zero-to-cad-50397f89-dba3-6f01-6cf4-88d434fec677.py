import sand3d as s3d

SIDE_COUNT = 8
POLYGON_DIAMETER = 33
EXTRUSION_HEIGHT = 20
CHAMFER_DISTANCE = 2

part = s3d.extrude("ChamferedOctagonalPrism", s3d.polygon(SIDE_COUNT, POLYGON_DIAMETER), EXTRUSION_HEIGHT)
s3d.chamfer(part, CHAMFER_DISTANCE, edges="side")