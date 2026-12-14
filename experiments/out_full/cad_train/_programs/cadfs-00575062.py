import sand3d as s3d
import math

WIDTH = 150
LENGTH = 130
DEPTH = 50
OFFSET_DISTANCE = 25
DRAFT_ANGLE = 20

inset = DEPTH * math.tan(math.radians(DRAFT_ANGLE))
part = s3d.extrude("Drafted extrusion", s3d.rect(WIDTH, LENGTH), DEPTH, taper=DRAFT_ANGLE)
