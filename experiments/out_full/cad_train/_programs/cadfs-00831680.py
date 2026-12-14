import sand3d as s3d
import math

BODY_WIDTH = 10.0
BODY_HEIGHT = 17.0
BODY_DEPTH = 30.0
CORNER_RADIUS = 2.0
FORK_GAP_WIDTH = 3.0
FORK_START_HEIGHT = 10.0
FORK_START_DEPTH = 22.0
HOLE_RADIUS = 2.0
HOLE_HEIGHT = 14.0
HOLE_DEPTH = 26.0
BEVEL_RADIUS = 1.2
BEVEL_SEGMENTS = 4

body = s3d.box("Forked body", BODY_WIDTH, BODY_HEIGHT, BODY_DEPTH)
s3d.fillet(body, CORNER_RADIUS, edges="all")
slot_depth = BODY_DEPTH - FORK_START_DEPTH
slot_height = BODY_HEIGHT - FORK_START_HEIGHT + CORNER_RADIUS
slot = s3d.at(s3d.box("Fork gap", FORK_GAP_WIDTH, slot_height, slot_depth + CORNER_RADIUS), y=FORK_START_HEIGHT - BODY_HEIGHT / 2, z=FORK_START_DEPTH)
s3d.fillet(slot, CORNER_RADIUS / 2, edges="all")
s3d.cut(body, slot)
EAR_OFFSET = (BODY_WIDTH - FORK_GAP_WIDTH) / 4
s3d.hole(body, 2 * HOLE_RADIUS, on=[s3d.Frame((-EAR_OFFSET, HOLE_HEIGHT - BODY_HEIGHT / 2, HOLE_DEPTH), normal=(0, 1, 0)), s3d.Frame((EAR_OFFSET, HOLE_HEIGHT - BODY_HEIGHT / 2, HOLE_DEPTH), normal=(0, 1, 0))])
s3d.soften(body, BEVEL_RADIUS, angle=35)
