import sand3d as s3d

SIDE = 152.4
DEPTH = 1879.6
CHAMFER_WIDTH = 25.4

prism = s3d.extrude("Chamfered rectangular prism", s3d.rect(SIDE, SIDE, chamfer=CHAMFER_WIDTH), DEPTH)
