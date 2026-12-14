import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 5.0
HEIGHT = 40.0
POCKET_START = 15.0
POCKET_HEIGHT = 20.0
POCKET_RADIAL_DEPTH = 3.0
CHAMFER_LENGTH = 5.0
FLANGE_EXTRA_RADIUS = 5.0
FLANGE_THICKNESS = 5.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_COUNT = 4
SLOT_WIDTH = 3.0
SLOT_COUNT = 4

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
flange_radius = outer_radius + FLANGE_EXTRA_RADIUS
hole_circle_radius = outer_radius + FLANGE_EXTRA_RADIUS / 2
inner_pocket_radius = inner_radius - POCKET_RADIAL_DEPTH
slot_radial_depth = WALL_THICKNESS + 0.2
body = s3d.revolve("body", [(inner_radius, 0), (outer_radius - CHAMFER_LENGTH, 0), (outer_radius - CHAMFER_LENGTH, HEIGHT - CHAMFER_LENGTH), (outer_radius, HEIGHT), (inner_radius, HEIGHT)])
flange = s3d.at(s3d.cylinder("flange", 2 * flange_radius, FLANGE_THICKNESS), z=HEIGHT - 1)
s3d.join(body, flange)
s3d.hole(body, MOUNT_HOLE_DIAMETER, depth=FLANGE_THICKNESS + 2, on=s3d.ring(MOUNT_HOLE_COUNT, hole_circle_radius).move(z=HEIGHT - 1))
slot = s3d.box("slot", slot_radial_depth, SLOT_WIDTH, HEIGHT)
slots = s3d.at(slot, x=-slot_radial_depth / 2, on=s3d.ring(SLOT_COUNT, inner_radius - slot_radial_depth / 2))
s3d.cut(body, slots)
