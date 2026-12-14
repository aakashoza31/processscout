import sand3d as s3d

WIDTH = 51.3
HEIGHT = 40.37
DEPTH = 22.352
CHAMFER_WIDTH = 12.7

section = s3d.poly([(0, 0), (0, HEIGHT), (CHAMFER_WIDTH - DEPTH, HEIGHT), (-DEPTH, HEIGHT - CHAMFER_WIDTH), (-DEPTH, 0)])
part = s3d.extrude("ChamferedExtrusion", section, WIDTH, both=True)
part = s3d.at(part, ry=90, y=-HEIGHT / 2)
