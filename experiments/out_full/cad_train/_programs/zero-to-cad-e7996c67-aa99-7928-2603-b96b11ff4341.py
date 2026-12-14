import sand3d as s3d

HUB_OUTER_DIA = 30.0
PULLEY_OUTER_DIA = 80.0
TOTAL_LENGTH = 20.0
SIDE_COUNT = 6

bottom = s3d.at(s3d.polygon(SIDE_COUNT, HUB_OUTER_DIA), on=s3d.Frame((0, 0, 0)))
top = s3d.at(s3d.polygon(SIDE_COUNT, PULLEY_OUTER_DIA), on=s3d.Frame((0, 0, TOTAL_LENGTH)))
shape = s3d.loft("Loft", bottom, top)
