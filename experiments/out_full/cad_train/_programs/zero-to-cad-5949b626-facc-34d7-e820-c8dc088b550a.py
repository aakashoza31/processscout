import sand3d as s3d

CAP_OUTER_DIAMETER = 80.0
CAP_WALL_THICKNESS = 5.0
CAP_HEIGHT = 30.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 15.0
RIB_FILLET_RADIUS = 0.5
OUTER_FLANGE_EXTRA_RADIUS = 10.0
OUTER_FLANGE_THICKNESS = 3.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 30.0
VENT_SLOT_WIDTH = 12.0
VENT_SLOT_HEIGHT = 4.0
VENT_SLOT_OFFSET = 8.0
CHAMFER_DISTANCE = 1.0

outer_radius = CAP_OUTER_DIAMETER / 2.0
inner_radius = outer_radius - CAP_WALL_THICKNESS
rib_outer_radius = inner_radius + RIB_THICKNESS
flange_outer_radius = outer_radius + OUTER_FLANGE_EXTRA_RADIUS

cap = s3d.tube("cap wall", CAP_OUTER_DIAMETER, inner_radius * 2, CAP_HEIGHT)
s3d.join(cap, s3d.at(s3d.cylinder("top flange", flange_outer_radius * 2, OUTER_FLANGE_THICKNESS), z=CAP_HEIGHT))
s3d.join(cap, s3d.tube("interior reinforcing rib", rib_outer_radius * 2, inner_radius * 2, RIB_HEIGHT))
s3d.hole(cap, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING, MOUNT_HOLE_SPACING).move(z=CAP_HEIGHT + OUTER_FLANGE_THICKNESS))
vent = s3d.at(s3d.box("vent cutter", flange_outer_radius * 2, VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT), x=flange_outer_radius, z=CAP_HEIGHT / 2 - VENT_SLOT_OFFSET - VENT_SLOT_HEIGHT / 2)
s3d.cut(cap, vent)
s3d.chamfer(cap, CHAMFER_DISTANCE, edges="top", angle=30)
