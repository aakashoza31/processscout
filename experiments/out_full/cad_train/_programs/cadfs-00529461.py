import sand3d as s3d

WIDTH = 30.0
LENGTH = 60.0
THICKNESS = 8.0
HOLE_DIAMETER = 5.5
COUNTERBORE_DIAMETER = 9.0
COUNTERBORE_DEPTH = 5.5
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 2.5
SLOT_BOTTOM = 2.75

body = s3d.box("Body", WIDTH, LENGTH, THICKNESS)
s3d.hole(body, HOLE_DIAMETER, on=(0, -8))
s3d.hole(body, HOLE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), on=(0, -8))
slot_tool = s3d.box("Side passage", WIDTH + 4.0, SLOT_WIDTH, SLOT_HEIGHT)
s3d.cut(body, s3d.at(slot_tool, y=-19.8, z=SLOT_BOTTOM), s3d.at(s3d.copy(slot_tool), y=0.0, z=SLOT_BOTTOM), s3d.at(s3d.copy(slot_tool), y=19.8, z=SLOT_BOTTOM))