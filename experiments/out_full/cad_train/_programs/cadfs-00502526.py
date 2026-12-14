import sand3d as s3d

LEFT_X = -12.5
BOTTOM_Y = -40.0
BOTTOM_RIGHT_X = -2.5
TOP_RIGHT_X = 22.5
TOP_Y = 80.0
DEPTH = 20.0

part = s3d.extrude("Part", s3d.poly([(-17.5, -60.0), (-7.5, -60.0), (17.5, 60.0), (-17.5, 60.0)]), DEPTH)