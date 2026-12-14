import sand3d as s3d

WIDTH = 60
DEPTH = 60
THICKNESS = 12
CORNER = 10
BEVEL = 1

outline = s3d.poly([(0, -DEPTH/2), (WIDTH/2, -DEPTH/2), (WIDTH/2, DEPTH/2), (-WIDTH/2, DEPTH/2), (-WIDTH/2, 0), (0, 0)], fillet=CORNER)
plate = s3d.extrude("plate", outline, THICKNESS)
s3d.chamfer(plate, BEVEL, edges="top")