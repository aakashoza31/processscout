import sand3d as s3d

LEFT_X = -49.97
RIGHT_X = 920.03
OUTER_LEFT_HALF_WIDTH = 529.73
OUTER_RIGHT_HALF_WIDTH = 314.73
PLATE_DEPTH = 19.0
EDGE_DETAIL_DEPTH = 2.0
THIN_DETAIL_DEPTH = 0.6

plate_width = RIGHT_X - LEFT_X
plate_center_x = (LEFT_X + RIGHT_X) / 2
plate = s3d.extrude("ParametricPlate", s3d.poly([
    (-plate_width / 2, -OUTER_LEFT_HALF_WIDTH),
    (plate_width / 2, -OUTER_RIGHT_HALF_WIDTH),
    (plate_width / 2, OUTER_RIGHT_HALF_WIDTH),
    (-plate_width / 2, OUTER_LEFT_HALF_WIDTH),
]), PLATE_DEPTH)
s3d.at(plate, x=0, y=0)
