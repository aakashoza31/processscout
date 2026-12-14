import sand3d as s3d
OUTER_RADIUS = 15.0
WALL_THICKNESS = 2.0
LENGTH = 40.0
RIB_WIDTH = 3.0
RIB_THICKNESS = 2.0
CHAMFER_DISTANCE = 0.8
HOLE_DIAMETER = 2.0
HOLE_SPACING = 12.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
CUTTER_EXTRA_DEPTH = WALL_THICKNESS + RIB_THICKNESS + 2.0

body = s3d.cylinder("body", OUTER_RADIUS * 2, LENGTH)
bore = s3d.cylinder("internal bore", INNER_RADIUS * 2, CUTTER_EXTRA_DEPTH)
bore = s3d.at(bore, z=(LENGTH - CUTTER_EXTRA_DEPTH) / 2)
s3d.cut(body, bore)
rib = s3d.box("internal rib", RIB_WIDTH, RIB_THICKNESS, LENGTH)
rib = s3d.at(rib, x=INNER_RADIUS - RIB_WIDTH / 2)
s3d.join(body, rib)
s3d.transform(body, x=-0.0243)