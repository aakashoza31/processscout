import sand3d as s3d

BASE_X = 122.9
BASE_Y = 126.86
APEX_Y = -8.4
HEIGHT = 60.0

base = s3d.poly([(-BASE_X, BASE_Y), (BASE_Y, BASE_X), (BASE_X, -BASE_Y), (-BASE_Y, -BASE_X)])
# A 0.02 mm end section stands in for the pyramid's single apex point.
TIP_HALF_WIDTH = 0.01
tip = s3d.poly([(-TIP_HALF_WIDTH, TIP_HALF_WIDTH), (TIP_HALF_WIDTH, TIP_HALF_WIDTH), (TIP_HALF_WIDTH, -TIP_HALF_WIDTH), (-TIP_HALF_WIDTH, -TIP_HALF_WIDTH)])
tip = s3d.at(tip, y=APEX_Y, z=HEIGHT)
pyramid = s3d.loft("LoftedSolid", base, tip)
