import sand3d as s3d

OUTER_DIAMETER = 80.0
LENGTH = 60.0
WALL_THICKNESS = 3.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 12.0

part = s3d.tube("Part", OUTER_DIAMETER, OUTER_DIAMETER - WALL_THICKNESS * 2, LENGTH)
s3d.fillet(part, 2.0, edges="top bottom")
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, LENGTH), on=s3d.ring(3, (OUTER_DIAMETER - WALL_THICKNESS * 2) / 2 - RIB_THICKNESS / 2))
s3d.join(part, ribs)