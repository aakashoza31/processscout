import sand3d as s3d
OUTER_RADIUS = 40
INNER_RADIUS = 20
OUTER_WALL_THICKNESS = 5
GAP_THICKNESS = 2
INNER_WALL_THICKNESS = 3
BORE_RADIUS = 5
HEIGHT = 30
RIB_WIDTH = 4
RIB_ANGLE_SPACING = 180
BEVEL_DEPTH = 2
BEVEL_HEIGHT = 5
MOUNT_HOLE_DIA = 4
MOUNT_OFFSET = 15
POCKET_WIDTH = 10
POCKET_DEPTH = 5
outer_wall_inner_radius = OUTER_RADIUS - OUTER_WALL_THICKNESS
inner_wall_outer_radius = outer_wall_inner_radius - GAP_THICKNESS
inner_wall_inner_radius = inner_wall_outer_radius - INNER_WALL_THICKNESS
outer = s3d.tube("outer wall", OUTER_RADIUS * 2, outer_wall_inner_radius * 2, HEIGHT)
inner = s3d.tube("inner wall", inner_wall_outer_radius * 2, inner_wall_inner_radius * 2, HEIGHT)
retainer = s3d.join(outer, inner)
rib_length = outer_wall_inner_radius - inner_wall_inner_radius
rib_center_radius = (outer_wall_inner_radius + inner_wall_inner_radius) / 2
rib = s3d.extrude("radial ribs", s3d.rect(rib_length, RIB_WIDTH), HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(2, rib_center_radius, angle=RIB_ANGLE_SPACING))
s3d.join(retainer, ribs)