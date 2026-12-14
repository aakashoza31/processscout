import sand3d as s3d

HALF_WIDTH = 25
HEIGHT = 1200
CUT_ENDPOINT_Y = 135.31
CUT_ENDPOINT_Z = 1039.69
CUT_START_Y = -HALF_WIDTH
CUT_START_Z = HEIGHT
BODY_Y_MAX = HALF_WIDTH

slope = (CUT_ENDPOINT_Z - CUT_START_Z) / (CUT_ENDPOINT_Y - CUT_START_Y)
top_z_at_body_edge = CUT_START_Z + slope * (BODY_Y_MAX - CUT_START_Y)
profile = s3d.poly([(-HALF_WIDTH, 0), (HALF_WIDTH, 0), (HALF_WIDTH, top_z_at_body_edge), (-HALF_WIDTH, HEIGHT)])
solid = s3d.extrude("ParametricSolid", profile, HALF_WIDTH * 2, on=s3d.Frame((-HALF_WIDTH, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))