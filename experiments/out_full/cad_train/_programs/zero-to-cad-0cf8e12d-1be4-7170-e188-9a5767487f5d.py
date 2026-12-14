import sand3d as s3d
OUTER_RADIUS = 30
INNER_RADIUS = 24
TOTAL_LENGTH = 80
NOSE_LENGTH = 15
NOSE_RADIUS = 12
VENT_SLOT_WIDTH = 6
VENT_SLOT_HEIGHT = 30
VENT_DEPTH = 3
HOLE_DIAMETER = 5
HOLE_DEPTH = 8
RIB_THICKNESS = 3
RIB_WIDTH = 18
RIB_HEIGHT = 12

body = s3d.revolve("result", [(INNER_RADIUS, 0), (OUTER_RADIUS, 0), (OUTER_RADIUS, TOTAL_LENGTH - NOSE_LENGTH), (NOSE_RADIUS, TOTAL_LENGTH), (INNER_RADIUS, TOTAL_LENGTH)])
body = s3d.transform(body, rx=-90, y=-TOTAL_LENGTH / 2, z=OUTER_RADIUS)
vent = s3d.box("vent cutter", VENT_DEPTH, VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT)
vent = s3d.at(vent, x=OUTER_RADIUS - VENT_DEPTH / 2, y=0, z=OUTER_RADIUS - VENT_SLOT_HEIGHT / 2)
body = s3d.cut(body, vent)
frames = [s3d.Frame((OUTER_RADIUS, y, OUTER_RADIUS), normal=(1, 0, 0)) for y in (-TOTAL_LENGTH / 4, 0, TOTAL_LENGTH / 4)]
body = s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=frames)
rib = s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT)
rib = s3d.at(rib, x=INNER_RADIUS + RIB_THICKNESS / 2, y=0, z=OUTER_RADIUS - RIB_HEIGHT / 2)
body = s3d.join(body, rib)