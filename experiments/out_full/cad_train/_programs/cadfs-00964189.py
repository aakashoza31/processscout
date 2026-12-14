import sand3d as s3d

WIDTH = 13.0
LENGTH = 15.0
HEIGHT = 21.0
SLOT_CIRCLE_X = -3.25
SLOT_CIRCLE_RADIUS = 2.65
SLOT_NECK_HALF_WIDTH = 1.5
SLOT_NECK_START_X = -0.926
SLOT_END_X = WIDTH / 2
STEP_START_X = 1.5
STEP_DEPTH = 5.0
POCKET_CENTER_X = -2.0
POCKET_CENTER_Z = 8.0
POCKET_RADIUS = 3.0
HOLE_RADIUS = 1.75
POCKET_DEPTH = 2.0
BEVEL_WIDTH = 1.0

body = s3d.box("Body", WIDTH, LENGTH, HEIGHT)
slot_circle = s3d.at(s3d.extrude("Slot round end", s3d.circle(2 * SLOT_CIRCLE_RADIUS), HEIGHT + 2), x=SLOT_CIRCLE_X, z=-1)
neck = s3d.at(s3d.box("Slot neck", SLOT_END_X - SLOT_NECK_START_X, 2 * SLOT_NECK_HALF_WIDTH, HEIGHT + 2), x=(SLOT_NECK_START_X + SLOT_END_X) / 2, z=-1)
s3d.cut(body, slot_circle, neck)
step = s3d.at(s3d.box("Top step", WIDTH / 2 - STEP_START_X, LENGTH + 2, STEP_DEPTH), x=(STEP_START_X + WIDTH / 2) / 2, z=HEIGHT - STEP_DEPTH)
s3d.cut(body, step)
front = s3d.Frame((POCKET_CENTER_X, -LENGTH / 2, POCKET_CENTER_Z), normal=(0, -1, 0))
s3d.pocket(body, s3d.polygon(6, 2 * POCKET_RADIUS), depth=POCKET_DEPTH, on=front)
s3d.hole(body, 2 * HOLE_RADIUS, on=front, depth=POCKET_DEPTH + 1)
s3d.fillet(body, BEVEL_WIDTH, edges="side")