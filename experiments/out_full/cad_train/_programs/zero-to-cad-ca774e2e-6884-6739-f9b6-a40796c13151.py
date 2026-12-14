import sand3d as s3d
import math
KNOB_WIDTH = 70
KNOB_HEIGHT = 30
KNOB_RADIUS = 8
BASE_THICKNESS = 8
FILLET_RADIUS = 1.5
POCKET_WIDTH = 45
POCKET_DEPTH = 5
THREAD_HOLE_DIAMETER = 3.2
THREAD_HOLE_DEPTH = 12
RIB_WIDTH = 5
RIB_THICKNESS = 2
arc_center_y = (KNOB_WIDTH ** 2 / 4 + (KNOB_HEIGHT - KNOB_RADIUS) ** 2 - KNOB_HEIGHT ** 2) / (2 * (KNOB_HEIGHT - KNOB_RADIUS - KNOB_HEIGHT))
arc_radius = KNOB_HEIGHT - arc_center_y
left_arc_angle = math.degrees(math.atan2(KNOB_HEIGHT - KNOB_RADIUS - arc_center_y, -KNOB_WIDTH / 2))
right_arc_angle = math.degrees(math.atan2(KNOB_HEIGHT - KNOB_RADIUS - arc_center_y, KNOB_WIDTH / 2))
profile = s3d.poly([(-KNOB_WIDTH / 2, 0), (-KNOB_WIDTH / 2, KNOB_HEIGHT - KNOB_RADIUS), s3d.arc(center=(0, arc_center_y), r=arc_radius, start=left_arc_angle, end=right_arc_angle), (KNOB_WIDTH / 2, 0)])
base = s3d.extrude("knob", profile, BASE_THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_WIDTH), x=KNOB_WIDTH / 2 + RIB_WIDTH / 2, z=(BASE_THICKNESS - RIB_WIDTH) / 2)
s3d.join(base, rib)
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=base.face("top"))
s3d.hole(base, THREAD_HOLE_DIAMETER, depth=THREAD_HOLE_DEPTH, on=(0, 0))
s3d.fillet(base, FILLET_RADIUS, edges="bottom")