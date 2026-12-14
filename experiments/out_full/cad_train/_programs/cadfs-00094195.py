import sand3d as s3d

OUTER_RADIUS = 34.925
THICKNESS = 7.62
RIM_FILLET_RADIUS = 2.54

part = s3d.cylinder("Part", OUTER_RADIUS * 2, THICKNESS)
s3d.fillet(part, RIM_FILLET_RADIUS, edges="top")