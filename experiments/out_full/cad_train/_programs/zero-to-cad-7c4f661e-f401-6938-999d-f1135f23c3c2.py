import sand3d as s3d
import math
HEX_DIA_CIRC = 80
THICKNESS = 10
CENTRAL_HOLE_DIA = 20
EDGE_FILLET = 1
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_RADIUS = 30
OUTER_HOLE_DIA = 6
OUTER_HOLE_RADIUS = HEX_DIA_CIRC / 2 - 5
OUTER_HOLE_COUNT = 12
SLOT_COUNT = 6
SLOT_LENGTH = 30
SLOT_WIDTH = 5
SLOT_DEPTH = 6
SLOT_MARGIN = 5
SLOT_RADIUS = HEX_DIA_CIRC / 2 - SLOT_MARGIN
CHAMFER_DIST = 0.5
base = s3d.extrude("base", s3d.polygon(6, HEX_DIA_CIRC), THICKNESS)
s3d.fillet(base, EDGE_FILLET, edges="side")
s3d.hole(base, CENTRAL_HOLE_DIA)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_RADIUS))
s3d.hole(base, OUTER_HOLE_DIA, on=s3d.ring(OUTER_HOLE_COUNT, OUTER_HOLE_RADIUS))
slot_tool = s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, SLOT_DEPTH)
slots = s3d.at(slot_tool, on=s3d.ring(SLOT_COUNT, SLOT_RADIUS), z=THICKNESS - SLOT_DEPTH)
s3d.cut(base, slots)
s3d.chamfer(base, CHAMFER_DIST, edges="top")