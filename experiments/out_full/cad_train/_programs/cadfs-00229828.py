import sand3d as s3d

WIDTH = 254
HEIGHT = 127
DEPTH = 203.2
CHAMFER_WIDTH = 127

shape = s3d.extrude("ChamferedExtrusion", s3d.poly([(-WIDTH, 0), (-CHAMFER_WIDTH, 0), (0, HEIGHT), (-WIDTH, HEIGHT)]), DEPTH)
s3d.at(shape, x=WIDTH / 2, y=-HEIGHT / 2)