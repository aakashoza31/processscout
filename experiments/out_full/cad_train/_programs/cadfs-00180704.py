import sand3d as s3d

WIDTH = 76.2
DEPTH = 38.1
EXTRUSION_LENGTH = 1143
FILLET_RADIUS = 6.35

s3d.extrude("Filleted rectangular prism", s3d.rect(WIDTH, DEPTH, r=FILLET_RADIUS), EXTRUSION_LENGTH)