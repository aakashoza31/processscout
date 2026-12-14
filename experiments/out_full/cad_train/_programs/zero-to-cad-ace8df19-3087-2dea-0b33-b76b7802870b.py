import sand3d as s3d
BODY_HEIGHT = 80
OUTER_RADIUS = 30
WALL_THICKNESS = 3
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
PORT_RADIUS = 8
VENT_SLOT_WIDTH = 10
VENT_SLOT_HEIGHT = 20
VENT_SLOT_CENTER_Z = 30
RIB_COUNT = 6
RIB_WIDTH = 5
RIB_HEIGHT = 6
CHAMFER_DISTANCE = 0.8
shell = s3d.tube("shell", OUTER_RADIUS * 2, INNER_RADIUS * 2, BODY_HEIGHT)
vent = s3d.extrude("vent cutter", s3d.rect(WALL_THICKNESS * 2, VENT_SLOT_WIDTH), VENT_SLOT_HEIGHT)
vent = s3d.at(vent, x=OUTER_RADIUS, y=0, z=VENT_SLOT_CENTER_Z - VENT_SLOT_HEIGHT / 2)
s3d.cut(shell, vent)
rib = s3d.extrude("rib", s3d.rect(RIB_HEIGHT, BODY_HEIGHT), RIB_WIDTH)
ribs = s3d.at(rib, x=INNER_RADIUS - RIB_HEIGHT / 2, on=s3d.ring(RIB_COUNT, 0))
s3d.join(shell, ribs)
s3d.chamfer(shell, CHAMFER_DISTANCE, edges="top", angle=30)