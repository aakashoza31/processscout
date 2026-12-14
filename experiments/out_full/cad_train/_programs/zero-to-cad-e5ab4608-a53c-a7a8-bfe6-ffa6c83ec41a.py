import sand3d as s3d

CHANNEL_LENGTH = 80.0
INNER_RADIUS = 30.0
WALL_THICKNESS = 2.0
SLOT_WIDTH = 10.0
SLOT_CENTER_Z = 0.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 30.0
CHAMFER_SIZE = 0.5
END_FLANGE_THICKNESS = 3.0
END_FLANGE_RADIUS = INNER_RADIUS + WALL_THICKNESS + 2.0

outer_radius = INNER_RADIUS + WALL_THICKNESS
body_depth = CHANNEL_LENGTH + 2 * END_FLANGE_THICKNESS + 2 * WALL_THICKNESS
body = s3d.tube("channel", 2 * outer_radius, 2 * INNER_RADIUS, body_depth)
# tube is centred on XY and starts at zero; source body is centred about z=0.
body = s3d.at(body, z=-body_depth / 2)
slot = s3d.box("slot_tool", body_depth, WALL_THICKNESS + 0.2, SLOT_WIDTH)
slot = s3d.at(slot, x=INNER_RADIUS + WALL_THICKNESS / 2, z=SLOT_CENTER_Z)
s3d.cut(body, slot)
s3d.hole(body, HOLE_DIAMETER, depth=WALL_THICKNESS + 0.5, on=[s3d.Frame((INNER_RADIUS + WALL_THICKNESS / 2 + (WALL_THICKNESS + 0.5) / 2, 0, -HOLE_SPACING / 2), normal=(1, 0, 0)), s3d.Frame((INNER_RADIUS + WALL_THICKNESS / 2 + (WALL_THICKNESS + 0.5) / 2, 0, HOLE_SPACING / 2), normal=(1, 0, 0))])

# Each collar spans from the end of the nominal channel outward.
collar = s3d.tube("end_flange", 2 * END_FLANGE_RADIUS, 2 * INNER_RADIUS, END_FLANGE_THICKNESS)
collar = s3d.at(collar, z=CHANNEL_LENGTH / 2)
collar2 = s3d.copy(collar)
collar2 = s3d.at(collar2, z=-CHANNEL_LENGTH / 2 - END_FLANGE_THICKNESS)
s3d.join(body, collar, collar2)
s3d.chamfer(body, CHAMFER_SIZE, edges="all", angle=1.0)