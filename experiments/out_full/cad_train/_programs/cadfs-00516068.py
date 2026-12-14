import sand3d as s3d
LENGTH = 1219.2
HEIGHT = 76.2
DEPTH = 19.05
OFFSET = 25.4
CHAMFER_WIDTH = 5.08
bar = s3d.extrude("ChamferedBar", s3d.poly([(-HEIGHT / 2, 0), (HEIGHT / 2, 0), (HEIGHT / 2, DEPTH), (-HEIGHT / 2 + CHAMFER_WIDTH, DEPTH), (-HEIGHT / 2, DEPTH - CHAMFER_WIDTH)]), LENGTH)
bar = s3d.transform(bar, rx=90, rz=90, x=-LENGTH / 2)