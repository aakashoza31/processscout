import sand3d as s3d

OUTER_DIAMETER = 44.45
EXTRUSION_DEPTH = 38.1
EXTRUSION_OFFSET = 25.4
CUT_START_HORIZONTAL = -22.225
CUT_START_VERTICAL = 8.89
CUT_END_HORIZONTAL = 64.35
CUT_END_VERTICAL = 49.26

cut_slope = (CUT_END_VERTICAL - CUT_START_VERTICAL) / (CUT_END_HORIZONTAL - CUT_START_HORIZONTAL)
plane_height = CUT_START_VERTICAL + cut_slope * (0 - CUT_START_HORIZONTAL)
plane = s3d.Frame((0, 0, plane_height), normal=(0, -cut_slope, 1))
body = s3d.cylinder("ParametricSlopedCylinder", OUTER_DIAMETER, EXTRUSION_DEPTH)
s3d.split(body, plane, keep="below")