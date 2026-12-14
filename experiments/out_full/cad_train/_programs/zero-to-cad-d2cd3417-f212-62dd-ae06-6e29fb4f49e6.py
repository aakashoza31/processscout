import sand3d as s3d
import math

SHAFT_DIAMETER = 10.0
SHAFT_LENGTH = 60.0
HEAD_DIAMETER = 20.0
HEAD_HEIGHT = 12.0
DRAFT_ANGLE_DEG = 2.0
COUNTERBORE_DIAMETER = 6.0
COUNTERBORE_DEPTH = 5.0

r_shaft_top = SHAFT_DIAMETER / 2 + SHAFT_LENGTH * math.tan(math.radians(DRAFT_ANGLE_DEG))
bore_radius = COUNTERBORE_DIAMETER / 2
head_top_z = SHAFT_LENGTH + HEAD_HEIGHT
pin = s3d.revolve("Pin", [(bore_radius, 0), (SHAFT_DIAMETER / 2, 0), (r_shaft_top, SHAFT_LENGTH), (HEAD_DIAMETER / 2, head_top_z), (bore_radius, head_top_z)])