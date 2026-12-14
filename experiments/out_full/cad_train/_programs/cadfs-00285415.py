import sand3d as s3d
import math

WIDTH = 29.94
HEIGHT = 30
DEPTH = 36
CHAMFER_WIDTH = 0.1

part = s3d.box("Part", WIDTH, HEIGHT, DEPTH)
s3d.chamfer(part, CHAMFER_WIDTH, angle=math.degrees(0.5))
