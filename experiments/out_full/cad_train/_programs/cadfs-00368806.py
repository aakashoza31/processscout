import sand3d as s3d

DEPTH = 25.4
WALL_THICKNESS = 2.54
# XY coordinates in mm of the six measured perimeter corners, rounded to 0.01 mm.
OUTLINE = [(-70.26, 24.82), (-13.64, 73.26), (56.63, 48.44), (70.26, -24.82), (13.64, -73.26), (-56.63, -48.44)]

tray = s3d.extrude("Tray", s3d.poly(OUTLINE), DEPTH)
inner = s3d.extrude("inner", s3d.offset(s3d.poly(OUTLINE), -WALL_THICKNESS), DEPTH - WALL_THICKNESS)
s3d.at(inner, z=WALL_THICKNESS)
s3d.cut(tray, inner)
