import sand3d as s3d

OUTER_DIAMETER = 14.8
OVERALL_DEPTH = 20.0
BORE_DIAMETER = 8.0
BORE_DEPTH = 15.0

part = s3d.cylinder("ParametricCylinder", OUTER_DIAMETER, OVERALL_DEPTH)
s3d.hole(part, BORE_DIAMETER, depth=BORE_DEPTH, on=part.face("top"))