import sand3d as s3d
import math

BASE_RADIUS = 110.25
HEIGHT = 203.2
VERTEX_COUNT = 6

pyramid = s3d.extrude("HexagonalPyramid", s3d.polygon(VERTEX_COUNT, 2 * BASE_RADIUS), HEIGHT, taper=math.degrees(math.atan(BASE_RADIUS * math.cos(math.pi / VERTEX_COUNT) / HEIGHT)), on=s3d.Frame().turn(rz=9.5))
