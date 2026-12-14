import sand3d as s3d
OUTER_DIAMETER = 80
SHELL_THICKNESS = 3
DOME_HEIGHT = 30
POCKET_RADIUS = 20
POCKET_DEPTH = 10
BEVEL_CHAMFER = 2
HOLE_DIAMETER = 5
HOLE_COUNT = 8
RIB_WIDTH = 6
RIB_THICKNESS = 2
RIB_HEIGHT = DOME_HEIGHT / 2

outer_radius = OUTER_DIAMETER / 2
total_height = DOME_HEIGHT + POCKET_DEPTH
cover = s3d.cylinder("Cover", OUTER_DIAMETER, total_height)
inner_cavity = s3d.at(s3d.cylinder("Inner cavity", OUTER_DIAMETER - 2 * SHELL_THICKNESS, total_height - 2 * SHELL_THICKNESS), z=SHELL_THICKNESS)
s3d.cut(cover, inner_cavity)
step_outer = s3d.at(s3d.cylinder("Step outer", OUTER_DIAMETER, BEVEL_CHAMFER), z=total_height - BEVEL_CHAMFER)
step_inner = s3d.at(s3d.cylinder("Step inner", OUTER_DIAMETER - 2 * BEVEL_CHAMFER, BEVEL_CHAMFER), z=total_height - BEVEL_CHAMFER)
s3d.cut(step_outer, step_inner)
s3d.cut(cover, step_outer)
pocket = s3d.at(s3d.cylinder("Diffuser pocket", 2 * POCKET_RADIUS, POCKET_DEPTH), z=DOME_HEIGHT)
s3d.cut(cover, pocket)
ribs = s3d.at(s3d.box("Internal ribs", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.ring(4, 0), x=outer_radius - SHELL_THICKNESS - RIB_WIDTH / 2, z=RIB_HEIGHT / 2)
s3d.join(cover, ribs)