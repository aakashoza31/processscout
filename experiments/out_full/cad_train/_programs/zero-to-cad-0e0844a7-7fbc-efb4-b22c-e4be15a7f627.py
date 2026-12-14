import sand3d as s3d
import math

PIPE_OUTER_DIA = 30.0
PIPE_THICKNESS = 2.0
ELBOW_CENTER_RADIUS = 40.0
ELBOW_ANGLE = 60.0
VENT_SLOT_WIDTH = 5.0
VENT_SLOT_HEIGHT = 2.0
CLEARANCE_HOLE_DIA = 4.0
CHAMFER_DIST = 0.5

PIPE_OUTER_RADIUS = PIPE_OUTER_DIA / 2
PIPE_INNER_RADIUS = PIPE_OUTER_RADIUS - PIPE_THICKNESS
OUTER_RADIUS = ELBOW_CENTER_RADIUS + PIPE_OUTER_RADIUS
INNER_RADIUS = ELBOW_CENTER_RADIUS + PIPE_INNER_RADIUS
MID_RADIUS = (OUTER_RADIUS + INNER_RADIUS) / 2
MID_ANGLE = ELBOW_ANGLE / 2

profile = s3d.poly([
    (OUTER_RADIUS, 0),
    (OUTER_RADIUS * math.cos(math.radians(15)), OUTER_RADIUS * math.sin(math.radians(15))),
    (OUTER_RADIUS * math.cos(math.radians(30)), OUTER_RADIUS * math.sin(math.radians(30))),
    (OUTER_RADIUS * math.cos(math.radians(45)), OUTER_RADIUS * math.sin(math.radians(45))),
    (OUTER_RADIUS * math.cos(math.radians(60)), OUTER_RADIUS * math.sin(math.radians(60))),
    (INNER_RADIUS * math.cos(math.radians(60)), INNER_RADIUS * math.sin(math.radians(60))),
    (INNER_RADIUS * math.cos(math.radians(45)), INNER_RADIUS * math.sin(math.radians(45))),
    (INNER_RADIUS * math.cos(math.radians(30)), INNER_RADIUS * math.sin(math.radians(30))),
    (INNER_RADIUS * math.cos(math.radians(15)), INNER_RADIUS * math.sin(math.radians(15))),
    (INNER_RADIUS, 0),
])
elbow = s3d.revolve("Elbow", profile, angle=ELBOW_ANGLE)
s3d.chamfer(elbow, CHAMFER_DIST)
slot_x = MID_RADIUS * math.cos(math.radians(MID_ANGLE))
slot_z = MID_RADIUS * math.sin(math.radians(MID_ANGLE))
slot = s3d.at(s3d.box("VentSlot", VENT_SLOT_WIDTH, PIPE_THICKNESS + 2, VENT_SLOT_HEIGHT), x=slot_x, z=slot_z)
s3d.cut(elbow, slot)
s3d.hole(elbow, CLEARANCE_HOLE_DIA, depth=PIPE_THICKNESS + 4, on=(slot_x, 0, slot_z))
s3d.transform(elbow, x=-34.2435, y=-23.6523)