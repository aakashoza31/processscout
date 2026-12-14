import sand3d as s3d

WIDTH = 450
HEIGHT = 130
OFFSET_DISTANCE = 25
THICKNESS = 5

x_left = -186.02
x_right = x_left + WIDTH
x_inner = 219.77
y_bottom = -51.22
y_top = y_bottom + HEIGHT
y_inner = 25.36
x_center = (x_left + x_right) / 2
y_center = (y_bottom + y_top) / 2

plate = s3d.extrude("ExtrudedPlate", s3d.poly([
    (x_left - x_center, y_bottom - y_center),
    (x_right - x_center, y_bottom - y_center),
    (x_inner - x_center, y_inner - y_center),
    (x_left - x_center, y_top - y_center),
]), THICKNESS)
s3d.at(plate, z=0)