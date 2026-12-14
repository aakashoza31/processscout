import sand3d as s3d

BASE_X = 0.0
BASE_Y = 0.0
TOP_Y = 500.0
SHOULDER_X = -99.98
SHOULDER_Y = 339.5
EXTRUSION_DEPTH = 10.0

plate = s3d.extrude("TriangularPlate", s3d.poly([(BASE_X, BASE_Y), (BASE_X, TOP_Y), (SHOULDER_X, SHOULDER_Y)]), EXTRUSION_DEPTH)