import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS = 20.0
WALL_THICKNESS = 3.0
HEIGHT = 10.0
WEB_THICKNESS = 4.0
WEB_WIDTH = 6.0
CHAMFER_DIST = 0.2
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_COUNT = 6

outer_wall_inner = OUTER_RADIUS - WALL_THICKNESS
inner_wall_outer = INNER_RADIUS + WALL_THICKNESS
actual_gap = outer_wall_inner - inner_wall_outer
web_radial = actual_gap + WALL_THICKNESS
web_center_x = (inner_wall_outer + outer_wall_inner) / 2
mount_radius = OUTER_RADIUS - WALL_THICKNESS / 2

outer = s3d.tube("outer wall", OUTER_RADIUS * 2, outer_wall_inner * 2, HEIGHT)
inner = s3d.tube("inner wall", inner_wall_outer * 2, INNER_RADIUS * 2, HEIGHT)
part = s3d.join(outer, inner)
web = s3d.at(s3d.box("radial web", web_radial, WEB_WIDTH, WEB_THICKNESS), x=web_center_x, z=HEIGHT - WEB_THICKNESS/2)
s3d.join(part, web)
s3d.hole(part, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_COUNT, mount_radius).move(z=HEIGHT/2), depth=HEIGHT/2)
