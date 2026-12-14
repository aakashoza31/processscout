import sand3d as s3d

OUTER_DIAMETER = 25.4
BORE_DIAMETER = 5.08
THICKNESS = 3.175
CHAMFER_WIDTH = 2.54

washer = s3d.cylinder("ParametricChamferedWasher", OUTER_DIAMETER, THICKNESS)
s3d.hole(washer, BORE_DIAMETER, csk=(BORE_DIAMETER + 2 * CHAMFER_WIDTH, 90))