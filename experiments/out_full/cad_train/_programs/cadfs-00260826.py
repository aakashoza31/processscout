import sand3d as s3d

OUTER_DIAMETER = 146.05
LENGTH = 57.15
EDGE_RADIUS = 5.08

part = s3d.cylinder("Part", OUTER_DIAMETER, LENGTH)
part = s3d.at(part, z=LENGTH / 2)
part = s3d.fillet(part, EDGE_RADIUS, edges="top")