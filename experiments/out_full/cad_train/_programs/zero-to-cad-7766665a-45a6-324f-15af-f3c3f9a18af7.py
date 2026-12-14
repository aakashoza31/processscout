import sand3d as s3d
import math

STEP = 5.0
BASE_OUTER = 70
TOP_OUTER = 30
INNER = 20

TAPER = math.degrees(math.atan((BASE_OUTER - TOP_OUTER) / 2 / STEP))
part = s3d.extrude("Loft", s3d.polygon(6, BASE_OUTER), STEP, taper=TAPER)
opening = s3d.extrude("opening", s3d.polygon(6, INNER), STEP)
s3d.cut(part, opening)
