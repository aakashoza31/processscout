import sand3d as s3d
LENGTH = 35.5
WIDTH = 6
HEIGHT = 7.5
HOLE_DIAMETER = 2.8
SIDE_HOLE_DEPTH = 12
TOP_HOLE_X = 9
TOP_HOLE_SPACING = 17.5
SIDE_HOLE_Z = 5
body = s3d.box("Body", LENGTH, WIDTH, HEIGHT)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 1, TOP_HOLE_SPACING), depth=HEIGHT)
s3d.hole(body, HOLE_DIAMETER, on=[s3d.Frame((LENGTH / 2, 0, SIDE_HOLE_Z), normal=(-1, 0, 0)), s3d.Frame((-LENGTH / 2, 0, SIDE_HOLE_Z), normal=(1, 0, 0))], depth=SIDE_HOLE_DEPTH)