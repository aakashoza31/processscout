import sand3d as s3d

LENGTH = 120
HEIGHT = 60
ARM_WIDTH = 27
THICKNESS = 4
HOLE_RADIUS = 2
CHAMFER_WIDTH = 1
EXTRUSION_OFFSET = 25

plate = s3d.extrude("Plate", s3d.poly([(0, 0), (LENGTH, 0), (LENGTH, ARM_WIDTH), (ARM_WIDTH, ARM_WIDTH), (ARM_WIDTH, HEIGHT), (0, HEIGHT)]), THICKNESS)
plate = s3d.at(plate, x=-LENGTH / 2, y=-HEIGHT / 2)
s3d.hole(plate, HOLE_RADIUS * 2, on=[(-LENGTH / 2 + 6, -HEIGHT / 2 + 50), (-LENGTH / 2 + 25, -HEIGHT / 2 + 6), (-LENGTH / 2 + 95, -HEIGHT / 2 + 6)])
s3d.chamfer(plate, CHAMFER_WIDTH, angle=30)