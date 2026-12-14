import sand3d as s3d

CHAMFER_DIST = 2.0
POLYGON_SIDES = 5
POLYGON_DIAMETER = 40
EXTRUSION_HEIGHT = 10

prism = s3d.extrude("PentagonalPrism", s3d.polygon(POLYGON_SIDES, POLYGON_DIAMETER), EXTRUSION_HEIGHT, on=s3d.Frame().turn(rz=90))
s3d.chamfer(prism, CHAMFER_DIST, edges="all")