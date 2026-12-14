import sand3d as s3d
import math

BASE_RADIUS = 12.5
TOP_RADIUS = 1.0
DEPTH = 7.5
BORE_RADIUS = 1.0
SEGMENTS = 128

body = s3d.extrude("Tapered body", s3d.circle(BASE_RADIUS * 2), DEPTH, taper=math.degrees(math.atan((BASE_RADIUS - TOP_RADIUS) / DEPTH)))
s3d.hole(body, BORE_RADIUS * 2)
