import sand3d as s3d

MAIN_X_LEFT = -5.54
MAIN_X_RIGHT = 4.46
MAIN_Y_HALF = 2.5
EXTENSION_LENGTH = 5.0
EXTENSION_Y_HALF = 7.5
THICKNESS = 5.0

plate = s3d.extrude("T_prism", s3d.poly([(-10, -7.5), (-5, -7.5), (-5, -2.5), (5, -2.5), (5, 2.5), (-5, 2.5), (-5, 7.5), (-10, 7.5)]), THICKNESS)
s3d.at(plate, x=-0.0408)