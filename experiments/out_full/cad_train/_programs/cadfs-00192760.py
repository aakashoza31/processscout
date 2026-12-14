import sand3d as s3d
import math

BASE_RADIUS = 50.0
BASE_DEPTH = 15.0
DRAFT_ANGLE = 15.0
BASE_BOTTOM_RADIUS = BASE_RADIUS - BASE_DEPTH * math.tan(math.radians(DRAFT_ANGLE))
TUBE_MAJOR_RADIUS = 12.5
TUBE_MINOR_RADIUS = 10.0
TUBE_HEIGHT = 75.0
BORE_MAJOR_RADIUS = 10.0
BORE_MINOR_RADIUS = 7.5
BORE_DEPTH = 50.0
BORE_BOTTOM_Z = 40.0

base = s3d.extrude("base", s3d.circle(2 * BASE_BOTTOM_RADIUS), BASE_DEPTH, taper=-DRAFT_ANGLE)
tube = s3d.at(s3d.extrude("tube", s3d.ellipse(2 * TUBE_MINOR_RADIUS, 2 * TUBE_MAJOR_RADIUS), TUBE_HEIGHT), z=BASE_DEPTH)
s3d.join(base, tube)
bore_tool = s3d.at(s3d.extrude("bore tool", s3d.ellipse(2 * BORE_MINOR_RADIUS, 2 * BORE_MAJOR_RADIUS), BORE_DEPTH), z=BORE_BOTTOM_Z)
s3d.cut(base, bore_tool)