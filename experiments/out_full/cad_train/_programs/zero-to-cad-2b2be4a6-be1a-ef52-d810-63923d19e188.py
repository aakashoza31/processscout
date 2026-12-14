import sand3d as s3d
import math

BASE_WIDTH_BOTTOM = 40.0
BASE_WIDTH_TOP = 20.0
BASE_HEIGHT = 30.0
SHELL_THICKNESS = 2.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 10.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = 3.0
SLOT_LENGTH = 12.0
SLOTS_PER_FACE = 3

slope = (BASE_WIDTH_BOTTOM - BASE_WIDTH_TOP) / (2 * BASE_HEIGHT)
taper_angle = math.degrees(math.atan(slope))
side_offset = SHELL_THICKNESS * math.sqrt(1 + slope**2)
inner_bottom_width = BASE_WIDTH_BOTTOM - 2 * slope * SHELL_THICKNESS - 2 * side_offset
outer = s3d.extrude("ServoArmBase", s3d.rect(BASE_WIDTH_BOTTOM, BASE_WIDTH_BOTTOM), BASE_HEIGHT, taper=taper_angle)
inner = s3d.at(s3d.extrude("Cavity", s3d.rect(inner_bottom_width, inner_bottom_width), BASE_HEIGHT - 2 * SHELL_THICKNESS, taper=taper_angle), z=SHELL_THICKNESS)
s3d.cut(outer, inner)
