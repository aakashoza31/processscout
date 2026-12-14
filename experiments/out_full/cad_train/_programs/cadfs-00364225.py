import sand3d as s3d

WIDTH = 5.0
HEIGHT = 5.0
LENGTH = 25.0
CORNER_RADIUS = 1.0

part = s3d.extrude("RoundedExtrusion", s3d.rect(WIDTH, HEIGHT, r=CORNER_RADIUS), LENGTH, on=s3d.Frame((0, 0, 0), normal=(0, 1, 0), up=(0, 0, 1)))