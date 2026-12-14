import sand3d as s3d

OVERALL_WIDTH = 560
OVERALL_DEPTH = 604
BASE_THICKNESS = 18
RAISED_DEPTH = 18
RAISED_HEIGHT = 42

raised_front_offset = OVERALL_DEPTH / 2 - RAISED_DEPTH
half_depth = OVERALL_DEPTH / 2
top_height = BASE_THICKNESS + RAISED_HEIGHT
profile = [(-half_depth, 0), (half_depth, 0), (half_depth, top_height), (raised_front_offset, top_height), (raised_front_offset, BASE_THICKNESS), (-half_depth, BASE_THICKNESS)]
solid = s3d.extrude("ParametricSolid", profile, OVERALL_WIDTH, both=True)
solid = s3d.at(solid, rx=90, rz=90)