import sand3d as s3d

LENGTH = 275.0
HEIGHT = 60.0
THICKNESS = 20.0
HOLE_DIAMETER = 3.0
HOLE_DEPTH = LENGTH / 2

body = s3d.box("Body", LENGTH, HEIGHT, THICKNESS)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.Frame((-LENGTH / 2, 0, THICKNESS / 2), normal=(-1, 0, 0)))