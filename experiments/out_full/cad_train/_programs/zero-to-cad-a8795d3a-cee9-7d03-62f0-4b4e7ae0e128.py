import sand3d as s3d

LENGTH = 70
WIDTH = 70
ARM = 10
THICKNESS = 8
HOLE_D = 3.5
HOLE_PITCH = 15
EDGE_BEVEL = 0.4

plate = s3d.extrude("L plate", s3d.poly([(-35, -35), (35, -35), (35, -25), (-25, -25), (-25, 35), (-35, 35)]), THICKNESS)
s3d.hole(plate, HOLE_D, on=s3d.grid(4, 1, HOLE_PITCH).move(x=-22.5, y=-30))
s3d.hole(plate, HOLE_D, on=s3d.grid(1, 4, 0, HOLE_PITCH).move(x=-30, y=-22.5))
s3d.chamfer(plate, EDGE_BEVEL, edges="top")