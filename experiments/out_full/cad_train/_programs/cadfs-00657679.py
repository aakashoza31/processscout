import sand3d as s3d

WIDTH = 50.8
DEPTH = 25.4
HEIGHT = 127.0
WALL = 2.54
LARGE_RADIUS = 14.2875
SMALL_RADIUS = 2.5527
LARGE_Z_LOW = 50.8
LARGE_Z_HIGH = 101.6
SMALL_Z_BOTTOM = 12.7
SMALL_Z_MIDDLE = 82.55
SMALL_Z_TOP = 120.65

shell = s3d.box("OuterShell", WIDTH, DEPTH, HEIGHT)
s3d.shell(shell, WALL, open="top")
s3d.hole(shell, LARGE_RADIUS * 2, on=s3d.Frame((0, -DEPTH / 2, LARGE_Z_LOW), normal=(0, 1, 0)))
s3d.hole(shell, LARGE_RADIUS * 2, on=s3d.Frame((0, -DEPTH / 2, LARGE_Z_HIGH), normal=(0, 1, 0)))
s3d.hole(shell, SMALL_RADIUS * 2, on=s3d.Frame((0, -DEPTH / 2, SMALL_Z_BOTTOM), normal=(0, 1, 0)))
s3d.hole(shell, SMALL_RADIUS * 2, on=s3d.Frame((0, -DEPTH / 2, SMALL_Z_MIDDLE), normal=(0, 1, 0)))
s3d.hole(shell, SMALL_RADIUS * 2, on=s3d.Frame((0, -DEPTH / 2, SMALL_Z_TOP), normal=(0, 1, 0)))
s3d.hole(shell, SMALL_RADIUS * 2, on=s3d.Frame((-18.52, -DEPTH / 2, 32.84), normal=(0, 1, 0)))
s3d.hole(shell, SMALL_RADIUS * 2, on=s3d.Frame((17.56, -DEPTH / 2, 68.76), normal=(0, 1, 0)))