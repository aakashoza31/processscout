import sand3d as s3d

WIDTH = 15
DEPTH = 10
HEIGHT = 5

shape = s3d.extrude("Union", s3d.poly([(-5, -5), (5, -5), (5, -2.5), (7.5, -2.5), (7.5, 2.5), (5, 2.5), (5, 5), (-5, 5)]), HEIGHT)
s3d.at(shape, x=-1.25)