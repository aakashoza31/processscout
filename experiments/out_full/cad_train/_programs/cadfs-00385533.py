import sand3d as s3d
LENGTH = 191
WIDTH = 15
HEIGHT = 15
HOLE_SIDE = 5
HOLE_OFFSET = 5

bar = s3d.box("ParametricBar", LENGTH, WIDTH, HEIGHT)
bar = s3d.hole(bar, HOLE_SIDE, depth=LENGTH, on=s3d.Frame((-LENGTH / 2, 0, HEIGHT / 2), normal=(1, 0, 0)))