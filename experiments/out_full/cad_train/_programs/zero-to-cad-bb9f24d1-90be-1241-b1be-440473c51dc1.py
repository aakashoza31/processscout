import sand3d as s3d

WIDTH = 100
DEPTH = 80
THICKNESS = 5
CORNER_R = 1
HOLE_D = 8
PAD_D = 7
PAD_H = 1
PAD_PITCH = 12

plate = s3d.extrude("plate", s3d.rect(WIDTH, DEPTH, r=CORNER_R), THICKNESS)
s3d.hole(plate, HOLE_D, on=s3d.grid(2, 2, 80, 60))
pads = s3d.at(s3d.cylinder("pad", PAD_D, PAD_H), on=s3d.grid(5, 5, PAD_PITCH, PAD_PITCH), z=THICKNESS)
s3d.join(plate, pads)