import sand3d as s3d

HEX_RADIUS = 50
EXTRUSION_HEIGHT = 10
CHAMFER_DISTANCE = 2

prism = s3d.extrude("ChamferedHexagonalPrism", s3d.polygon(6, HEX_RADIUS), EXTRUSION_HEIGHT)
s3d.chamfer(prism, CHAMFER_DISTANCE, edges="side")