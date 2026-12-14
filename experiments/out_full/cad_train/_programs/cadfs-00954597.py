import sand3d as s3d
import math

RADIUS = 127.0
EXTRUSION_DEPTH = 762.0
OFFSET_DISTANCE = 25.4

start_angle = math.degrees(math.atan2(15.48, 126.05))
profile = s3d.poly([(0, 0), s3d.arc(r=RADIUS, start=start_angle, end=90)])
sector = s3d.extrude("Sector", profile, EXTRUSION_DEPTH)
sector = s3d.at(sector, x=-RADIUS / 2, y=-RADIUS / 2)
