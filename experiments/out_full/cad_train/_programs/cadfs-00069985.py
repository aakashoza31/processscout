import sand3d as s3d
import math
BASE_RADIUS = 3.5
INITIAL_EXTRUSION_DEPTH = 6.0
DRAFTED_EXTRUSION_DEPTH = 15.0
DRAFT_ANGLE = 1.0
TOTAL_HEIGHT = INITIAL_EXTRUSION_DEPTH + DRAFTED_EXTRUSION_DEPTH
TOP_RADIUS = BASE_RADIUS - DRAFTED_EXTRUSION_DEPTH * math.tan(math.radians(DRAFT_ANGLE))
POCKET_HALF_WIDTH = 2.0
POCKET_DEPTH = 18.46
SLOT_HALF_WIDTH = 0.75
SLOT_HEIGHT = 7.0
TOP_FILLET_RADIUS = 0.5
body = s3d.extrude("Body", s3d.circle(2 * BASE_RADIUS), INITIAL_EXTRUSION_DEPTH)
draft = s3d.extrude("draft", s3d.circle(2 * BASE_RADIUS), DRAFTED_EXTRUSION_DEPTH, taper=DRAFT_ANGLE)
s3d.at(draft, z=INITIAL_EXTRUSION_DEPTH)
s3d.join(body, draft)
s3d.fillet(body, TOP_FILLET_RADIUS, edges="top")
pocket = s3d.box("square pocket", 2 * POCKET_HALF_WIDTH, 2 * POCKET_HALF_WIDTH, POCKET_DEPTH)
s3d.cut(body, pocket)
slot = s3d.box("transverse slot", 2 * SLOT_HALF_WIDTH, 2 * BASE_RADIUS + 2, SLOT_HEIGHT)
s3d.cut(body, slot)