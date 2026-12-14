import sand3d as s3d

OUTER_DIAMETER = 3.0
BORE_DIAMETER = 1.5
LENGTH = 150
BORE_DEPTH = 25

rod = s3d.cylinder("ParametricRod", OUTER_DIAMETER, LENGTH)
s3d.hole(rod, BORE_DIAMETER, depth=BORE_DEPTH, on=rod.face("top"))