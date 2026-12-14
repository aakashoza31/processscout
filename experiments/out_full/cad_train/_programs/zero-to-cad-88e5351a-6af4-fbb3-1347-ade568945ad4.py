import sand3d as s3d

OUTER_RADIUS = 45.0
THICKNESS = 8.0
OUTER_FILLET_RADIUS = 2.5
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 35.0
MOUNT_HOLE_COUNT = 8
VENT_COUNT = 12
VENT_WIDTH = 12.0
VENT_HEIGHT = 6.0
VENT_CENTER_RADIUS = 30.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 2.0

plate = s3d.cylinder("Disc", 2 * OUTER_RADIUS, THICKNESS)
s3d.fillet(plate, OUTER_FILLET_RADIUS, edges=["top", "bottom"])
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_OFFSET))
vent_tool = s3d.extrude("vent cutter", s3d.ellipse(VENT_WIDTH, VENT_HEIGHT), THICKNESS)
vent_tools = s3d.at(vent_tool, on=s3d.ring(VENT_COUNT, VENT_CENTER_RADIUS))
s3d.cut(plate, vent_tools)
