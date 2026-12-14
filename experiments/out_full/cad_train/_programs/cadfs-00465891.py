import sand3d as s3d

SIDE = 101.6
DEPTH = 76.2
FILLET_RADIUS = 2.54
CHAMFER_START_X = 21.66
CHAMFER_END_Y = 9.19

section = s3d.poly([(-SIDE / 2, -SIDE / 2), (SIDE / 2, -SIDE / 2), (SIDE / 2, CHAMFER_END_Y), (CHAMFER_START_X, SIDE / 2), (-SIDE / 2, SIDE / 2)])
prism = s3d.extrude("ChamferedPrism", section, DEPTH, both=True)
s3d.fillet(prism, FILLET_RADIUS, edges="all")