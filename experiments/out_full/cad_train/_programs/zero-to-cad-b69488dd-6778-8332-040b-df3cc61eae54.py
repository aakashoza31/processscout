import sand3d as s3d
LENGTH = 80.0
INLET_RADIUS = 15.0
OUTLET_RADIUS = 10.0
WALL_THICKNESS = 4.0
CHAMFER_SIZE = 1.0
BLIND_HOLE_DIAMETER = 6.0
BLIND_HOLE_DEPTH = 20.0
MOUNT_HOLE_DIAMETER = 8.0
POCKET_LENGTH = 12.0
POCKET_HEIGHT = 6.0
POCKET_THICKNESS = 3.0
outer = s3d.revolve("outer", [(0, 0), (INLET_RADIUS, 0), (OUTLET_RADIUS, LENGTH), (0, LENGTH)])
s3d.chamfer(outer, CHAMFER_SIZE, edges="rim", angle=45)
outer_slope = (INLET_RADIUS - OUTLET_RADIUS) / LENGTH
inner_bottom_z = WALL_THICKNESS
inner_bottom_radius = INLET_RADIUS - WALL_THICKNESS - outer_slope * inner_bottom_z
inner_top_radius = OUTLET_RADIUS - WALL_THICKNESS
cutter_extra = WALL_THICKNESS + CHAMFER_SIZE
inner_top_z = LENGTH + cutter_extra
inner = s3d.revolve("interior", [(0, inner_bottom_z), (inner_bottom_radius, inner_bottom_z), (inner_top_radius - outer_slope * cutter_extra, inner_top_z), (0, inner_top_z)])
s3d.cut(outer, inner)
pocket_depth = POCKET_THICKNESS + cutter_extra
pocket_center_x = INLET_RADIUS - WALL_THICKNESS / 2 + POCKET_THICKNESS / 2
pocket = s3d.at(s3d.box("pocket", pocket_depth, POCKET_LENGTH, POCKET_HEIGHT), x=pocket_center_x, z=LENGTH / 2 - POCKET_HEIGHT / 2)
s3d.cut(outer, pocket)
s3d.hole(outer, MOUNT_HOLE_DIAMETER, on=[(INLET_RADIUS / 2, 0, LENGTH / 2), (-INLET_RADIUS / 2, 0, LENGTH / 2), (OUTLET_RADIUS / 2, 0, LENGTH / 2), (-OUTLET_RADIUS / 2, 0, LENGTH / 2)])