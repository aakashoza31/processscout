import sand3d as s3d

LENGTH = 80
WIDTH = 12
THICKNESS = 6
ARM_WIDTH = 10
ARM_REACH = 20
HOLE_DIA = 4
HOLE_PITCH = 12

plate = s3d.extrude("plate", s3d.poly([(-LENGTH / 2, -16), (LENGTH / 2, -16), (LENGTH / 2, -4), (ARM_WIDTH, -4), (ARM_WIDTH, 16), (0, 16), (0, -4), (-LENGTH / 2, -4)]), THICKNESS)
s3d.hole(plate, HOLE_DIA, on=s3d.grid(3, 1, HOLE_PITCH).move(x=-HOLE_PITCH, y=-10))