import sand3d as s3d
import math
OUTER_RADIUS = 2.0
CHORD_HALF_WIDTH = 1.0
CHORD_HALF_HEIGHT = math.sqrt(OUTER_RADIUS ** 2 - CHORD_HALF_WIDTH ** 2)
EXTRUSION_DEPTH = 35.0
SLOT_HALF_WIDTH = 5.0
SLOT_HALF_HEIGHT = 0.5
SLOT_DEPTH = 1.0
profile = s3d.poly([s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=-60, end=60), (-CHORD_HALF_WIDTH, CHORD_HALF_HEIGHT), s3d.arc(center=(0, 0), r=OUTER_RADIUS, start=120, end=240), (CHORD_HALF_WIDTH, -CHORD_HALF_HEIGHT)])
body = s3d.extrude("main_body", profile, EXTRUSION_DEPTH)
slot = s3d.at(s3d.box("top_slot_tool", 2 * SLOT_HALF_WIDTH, 2 * SLOT_HALF_HEIGHT, SLOT_DEPTH), z=EXTRUSION_DEPTH - SLOT_DEPTH)
s3d.cut(body, slot)