import sand3d as s3d
import math

END_RADIUS = 250.0
HEIGHT = 700.0
WAIST_RADIUS = 169.37
ARC_RADIUS = 800.0
ARC_CENTER_RADIUS = WAIST_RADIUS + ARC_RADIUS

PROFILE = s3d.poly([
    (0, 0),
    (END_RADIUS, 0),
    s3d.arc(center=(ARC_CENTER_RADIUS, HEIGHT / 2), r=ARC_RADIUS, start=math.degrees(-math.pi + math.asin(HEIGHT / 2 / ARC_RADIUS)), end=math.degrees(-math.pi - math.asin(HEIGHT / 2 / ARC_RADIUS))),
    (END_RADIUS, HEIGHT),
    (0, HEIGHT),
])
solid = s3d.revolve("RevolvedSolid", PROFILE)