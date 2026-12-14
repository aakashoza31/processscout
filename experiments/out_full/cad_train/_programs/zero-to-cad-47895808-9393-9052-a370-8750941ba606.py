import sand3d as s3d

OUTER_DIAMETER = 80.0
THICKNESS = 15.0
INNER_DIAMETER = 30.0
FILLET_RADIUS = 2.0
THREADED_INSERT_DIAMETER = 8.0
THREADED_INSERT_DEPTH = 6.0
THREADED_COUNTERBORE_DIAMETER = 12.0
THREADED_COUNTERBORE_DEPTH = 3.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 30.0
OUTER_CHAMFER = 1.0

part = s3d.cylinder("Part", OUTER_DIAMETER, THICKNESS)
s3d.hole(part, INNER_DIAMETER, depth=THICKNESS - FILLET_RADIUS, on=part.face("top"))
s3d.fillet(part, FILLET_RADIUS, edges="top")
# The insert pocket and counterbore lie wholly inside the central bore.
slot_tool = s3d.at(s3d.box("slot cutter", SLOT_LENGTH, SLOT_WIDTH, THICKNESS * 2), z=-THICKNESS / 2)
s3d.cut(part, s3d.at(slot_tool, on=s3d.grid(2, 1, OUTER_DIAMETER - SLOT_WIDTH)))
s3d.chamfer(part, OUTER_CHAMFER, edges="top")