import sand3d as s3d

LENGTH = 60
WIDTH = 60
THICKNESS = 8
ARM = 20
HOLE_D = 6

plate = s3d.extrude("plate", s3d.poly([(-LENGTH / 2, -WIDTH / 2), (LENGTH / 2, -WIDTH / 2), (LENGTH / 2, WIDTH / 2), (LENGTH / 2 - ARM, WIDTH / 2), (LENGTH / 2 - ARM, -WIDTH / 2 + ARM), (-LENGTH / 2, -WIDTH / 2 + ARM)]), THICKNESS)
s3d.hole(plate, HOLE_D, on=(LENGTH / 2 - ARM / 2, 0))