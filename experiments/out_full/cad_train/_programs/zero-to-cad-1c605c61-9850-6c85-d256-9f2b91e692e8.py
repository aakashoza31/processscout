import sand3d as s3d

TAB_RADIUS = 7.0
TAB_HEIGHT = 12.0
BASE_THICKNESS = 2.0
HOOK_EXTENSION = 4.0
HOOK_HEIGHT = 3.0
SHELL_THICKNESS = 0.8
FILLET_RADIUS = 0.3
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 2.5
HOLE_OFFSET = 5.0

outer_radius = TAB_RADIUS + HOOK_EXTENSION
total_height = BASE_THICKNESS + HOOK_HEIGHT
chamfer_start_z = total_height - CHAMFER_DISTANCE
chamfer_top_radius = outer_radius - CHAMFER_DISTANCE
body = s3d.revolve("Body", [(0, 0), (TAB_RADIUS, 0), (TAB_RADIUS, BASE_THICKNESS), (outer_radius, BASE_THICKNESS), (outer_radius, chamfer_start_z), (chamfer_top_radius, total_height), (0, total_height)])
cavity_radius = outer_radius - SHELL_THICKNESS
cavity_bottom = BASE_THICKNESS + SHELL_THICKNESS
cavity_top = total_height - SHELL_THICKNESS
cavity = s3d.at(s3d.cylinder("ShellCavity", cavity_radius * 2, cavity_top - cavity_bottom), z=cavity_bottom)
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIAMETER, on=(HOLE_OFFSET, 0), depth=total_height)
s3d.soften(body, FILLET_RADIUS, angle=30)