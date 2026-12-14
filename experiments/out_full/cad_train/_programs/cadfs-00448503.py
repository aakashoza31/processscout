import sand3d as s3d

LENGTH = 71.53
HEIGHT = 23.82
DEPTH = 25.4
CHAMFER_WIDTH = 5.08

beam = s3d.extrude("Beam", s3d.poly([(0, 0), (HEIGHT, 0), (HEIGHT, DEPTH - CHAMFER_WIDTH), (HEIGHT - CHAMFER_WIDTH, DEPTH), (CHAMFER_WIDTH, DEPTH), (0, DEPTH - CHAMFER_WIDTH)]), LENGTH, on=s3d.Frame((-LENGTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1)))