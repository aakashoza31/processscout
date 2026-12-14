import sand3d as s3d
import math

BASE_WIDTH = 80.0
BASE_DEPTH = 70.0
BASE_HEIGHT = 20.0
UPPER_WIDTH = 60.0
UPPER_DEPTH = 50.0
RIM_CHAMFER = 2.0
PIN_DIAMETER = 6.0
PIN_LENGTH = 15.0
PIN_OFFSET_X = 20.0
PIN_OFFSET_Y = 15.0

chamfer_start_height = BASE_HEIGHT - RIM_CHAMFER
upper_taper = math.degrees(math.atan((BASE_WIDTH - UPPER_WIDTH) / (2 * chamfer_start_height)))
rim_taper = math.degrees(math.atan(RIM_CHAMFER / RIM_CHAMFER))
base = s3d.extrude("LoftedBase", s3d.rect(BASE_WIDTH, BASE_DEPTH), chamfer_start_height, taper=upper_taper)
rim = s3d.at(s3d.extrude("rim", s3d.rect(UPPER_WIDTH, UPPER_DEPTH), RIM_CHAMFER, taper=rim_taper), z=chamfer_start_height)
s3d.join(base, rim)