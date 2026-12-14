import sand3d as s3d

BASE_SIDE = 50
BASE_DEPTH = 5
UPPER_SIDE = 44
UPPER_DEPTH = 70
BORE_RADIUS = 19
BORE_DEPTH = 78.5

base = s3d.box("Parametric stepped bored solid", BASE_SIDE, BASE_SIDE, BASE_DEPTH)
upper = s3d.at(s3d.box("Upper", UPPER_SIDE, UPPER_SIDE, UPPER_DEPTH), z=BASE_DEPTH)
s3d.join(base, upper)
s3d.hole(base, 2 * BORE_RADIUS, depth=BORE_DEPTH, on=base.face("top"))