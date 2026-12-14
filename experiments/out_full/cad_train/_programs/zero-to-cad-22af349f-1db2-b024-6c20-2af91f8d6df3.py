import sand3d as s3d

COUPLER_LENGTH = 70
OUTER_DIA = 30
STEP_DIA = 20
WALL_THICKNESS = 4
HOLE_DIA = 6
HOLE_SPACING = 20
CHAMFER_LENGTH = 5

outer_radius = OUTER_DIA / 2
step_radius = STEP_DIA / 2
step_start = COUPLER_LENGTH - 30
inner_low_radius = outer_radius - WALL_THICKNESS
inner_high_radius = step_radius - WALL_THICKNESS
coupler = s3d.revolve("Coupler", [(inner_low_radius, 0), (outer_radius, 0), (outer_radius, step_start), (step_radius, step_start + CHAMFER_LENGTH), (step_radius, COUPLER_LENGTH), (inner_high_radius, COUPLER_LENGTH), (inner_high_radius, step_start + CHAMFER_LENGTH), (inner_low_radius, step_start)])
hole_depth = COUPLER_LENGTH + outer_radius
hole_start_z = -outer_radius
cutters = s3d.at(s3d.cylinder("HoleCutter", HOLE_DIA, hole_depth), on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING), z=hole_start_z)
s3d.cut(coupler, cutters)