import sand3d as s3d

WIDTH = 80
DEPTH = 60
THICKNESS = 3
ARM = 30
CORNER = 2
HOLE_D = 9
CSK_D = 15
CSK_ANGLE = 90
PITCH = 30

plate = s3d.extrude("plate", s3d.poly([(-WIDTH/2, -DEPTH/2), (WIDTH/2, -DEPTH/2), (WIDTH/2, -DEPTH/2 + ARM), (-WIDTH/2 + ARM, -DEPTH/2 + ARM), (-WIDTH/2 + ARM, DEPTH/2), (-WIDTH/2, DEPTH/2)], chamfer=CORNER), THICKNESS)
s3d.hole(plate, HOLE_D, on=s3d.grid(3, 1, PITCH, 0).move(y=-DEPTH/2 + ARM/2), csk=(CSK_D, CSK_ANGLE))