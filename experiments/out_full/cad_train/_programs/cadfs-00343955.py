import sand3d as s3d

LENGTH = 130.0
BASE_OUTER_X = 4.0
BASE_INNER_X = 3.0
TOP_OUTER_X = 0.5
TOP_Y = 10.0
RIDGE_Y = 8.57

profile = s3d.poly([(-BASE_OUTER_X, 0), (-TOP_OUTER_X, TOP_Y), (TOP_OUTER_X, TOP_Y), (BASE_OUTER_X, 0), (BASE_INNER_X, 0), (0, RIDGE_Y), (-BASE_INNER_X, 0)])
part = s3d.extrude("ParametricSolid", profile, LENGTH, both=True)
s3d.at(part, z=LENGTH / 2)