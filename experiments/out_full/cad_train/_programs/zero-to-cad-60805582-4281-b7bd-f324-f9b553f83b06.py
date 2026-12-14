import sand3d as s3d

WIDTH = 80.0
HEIGHT = 60.0
THICKNESS = 10.0
TOP_CHAMFER = 2.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 20.0

plate = s3d.extrude("plate", s3d.poly([(-WIDTH / 2, 0), (WIDTH / 2, 0), (WIDTH / 2, THICKNESS - TOP_CHAMFER), (WIDTH / 2 - TOP_CHAMFER, THICKNESS), (-WIDTH / 2 + TOP_CHAMFER, THICKNESS), (-WIDTH / 2, THICKNESS - TOP_CHAMFER)]), HEIGHT, both=True)
plate = s3d.at(plate, rx=90, z=THICKNESS / 2)
hole_frames = s3d.grid(3, 1, HOLE_SPACING, on=s3d.Frame((0, 0, THICKNESS)))
s3d.hole(plate, HOLE_DIAMETER, on=hole_frames)