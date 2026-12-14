import sand3d as s3d

WIDTH = 368.3
DEPTH = 304.8
THICKNESS = 6.35
CHAMFER = 5.08
HOLE_DIAMETER = 8.03
HOLE_X = 168.275
HOLE_Y = 136.525

plate = s3d.extrude("plate", s3d.rect(WIDTH, DEPTH), THICKNESS, taper=0)
plate = s3d.chamfer(plate, CHAMFER, edges="top")
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 336.55, 273.05))