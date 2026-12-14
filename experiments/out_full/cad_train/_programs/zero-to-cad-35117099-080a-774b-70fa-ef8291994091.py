import sand3d as s3d

WIDTH = 70
ARM = 20
CORNER_CUT = 10
THICKNESS = 10
HOLE_D = 8

plate = s3d.extrude("plate", s3d.poly([(-WIDTH/2, -WIDTH/2), (WIDTH/2, -WIDTH/2), (WIDTH/2, -WIDTH/2+ARM), (-WIDTH/2+ARM+CORNER_CUT, -WIDTH/2+ARM), (-WIDTH/2+ARM, -WIDTH/2+ARM+CORNER_CUT), (-WIDTH/2+ARM, WIDTH/2), (-WIDTH/2, WIDTH/2)]), THICKNESS)
s3d.hole(plate, HOLE_D, on=[(-WIDTH/2+ARM/2, 0)])