import sand3d as s3d
OUTER_RADIUS = 30.0
HEIGHT = 40.0
WALL_THICKNESS = 3.0
BEARING_BORE_DIAMETER = 20.0
RIB_THICKNESS = 1.0
RIB_HEIGHT = 5.0
VENT_HOLE_DIAMETER = 8.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_PATTERN_COUNT = 4
MOUNT_HOLE_RADIUS = OUTER_RADIUS - WALL_THICKNESS / 2 - 2.0
CHAMFER_DISTANCE = 0.8

inner_radius = OUTER_RADIUS - WALL_THICKNESS
rib_inner_radius = inner_radius - RIB_THICKNESS
cutter_extra_depth = WALL_THICKNESS + 0.5
housing = s3d.extrude("Housing wall", s3d.circle(OUTER_RADIUS * 2), HEIGHT - 2 * WALL_THICKNESS)
housing = s3d.at(housing, z=WALL_THICKNESS)
s3d.hole(housing, inner_radius * 2)
bottom = s3d.extrude("Bottom cap", s3d.circle(OUTER_RADIUS * 2), WALL_THICKNESS)
top = s3d.extrude("Top cap", s3d.circle(OUTER_RADIUS * 2), WALL_THICKNESS)
top = s3d.at(top, z=HEIGHT - WALL_THICKNESS)
s3d.join(housing, bottom, top)
s3d.hole(housing, BEARING_BORE_DIAMETER, depth=HEIGHT + cutter_extra_depth)
rib = s3d.extrude("Inner rib", s3d.circle(inner_radius * 2), RIB_HEIGHT)
rib = s3d.at(rib, z=HEIGHT / 2 - RIB_HEIGHT / 2)
s3d.hole(rib, rib_inner_radius * 2)
s3d.join(housing, rib)
vent = s3d.cylinder("Vent cutter", VENT_HOLE_DIAMETER, cutter_extra_depth)
vent = s3d.at(vent, x=OUTER_RADIUS - WALL_THICKNESS / 2, z=HEIGHT / 4)
s3d.cut(housing, vent)
s3d.hole(housing, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_PATTERN_COUNT, MOUNT_HOLE_RADIUS))
s3d.chamfer(housing, CHAMFER_DISTANCE, edges="all", angle=1.0)