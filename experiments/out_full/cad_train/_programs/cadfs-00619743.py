import sand3d as s3d
import math

RADIUS = 15
HEIGHT = 20
REVOLVE_ANGLE_DEGREES = 330

sector = s3d.revolve("RevolvedPart", [(0, 0), (RADIUS, 0), (RADIUS, HEIGHT), (0, HEIGHT)], angle=REVOLVE_ANGLE_DEGREES)
s3d.transform(sector, y=HEIGHT / 2, z=RADIUS, rx=90)