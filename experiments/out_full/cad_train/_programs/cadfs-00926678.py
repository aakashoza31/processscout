import sand3d as s3d

WIDTH = 17
HEIGHT = 7.5
BLOCK_DEPTH = 18
ARCH_RADIUS = 6.5

part = s3d.box("Part", WIDTH, BLOCK_DEPTH, HEIGHT)
s3d.hole(part, ARCH_RADIUS * 2, on=s3d.Frame((0, 0, 0), normal=(0, 1, 0)))
