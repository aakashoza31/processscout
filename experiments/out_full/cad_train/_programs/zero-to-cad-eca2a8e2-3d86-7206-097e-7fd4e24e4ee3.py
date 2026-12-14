import sand3d as s3d

CONE_HEIGHT = 70.0
BASE_RADIUS = 30.0
TOP_RADIUS = 10.0
BASE_FILLET = 2.0
HOLE_CLEARANCE_DIA = 5.0
HOLE_OFFSET = 5.0

solid = s3d.cone("Solid", BASE_RADIUS * 2, CONE_HEIGHT, d2=TOP_RADIUS * 2)
s3d.fillet(solid, BASE_FILLET, edges="bottom")
s3d.hole(solid, HOLE_CLEARANCE_DIA, depth=CONE_HEIGHT * 2, on=s3d.Frame((0, BASE_RADIUS - HOLE_OFFSET, 0), normal=(1, 0, 0)))
s3d.hole(solid, HOLE_CLEARANCE_DIA, depth=CONE_HEIGHT * 2, on=s3d.Frame((0, -(BASE_RADIUS - HOLE_OFFSET), 0), normal=(-1, 0, 0)))