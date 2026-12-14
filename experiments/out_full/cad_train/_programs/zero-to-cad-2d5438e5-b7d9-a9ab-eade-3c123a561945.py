import sand3d as s3d

OUTER_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 3.0
TOP_THICKNESS = 2.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = 2.0
VENT_DIAMETER = 6.0
CHAMFER_EDGE = 1.0
CHAMFER_TOP = 0.8
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_RADIUS_OFFSET = 5.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
rib_outer_radius = inner_radius - RIB_THICKNESS
rib_inner_radius = rib_outer_radius - RIB_THICKNESS
mount_hole_radius = outer_radius - WALL_THICKNESS - MOUNT_HOLE_RADIUS_OFFSET
inner_depth = CAP_HEIGHT - TOP_THICKNESS
rib_z = CAP_HEIGHT - TOP_THICKNESS - RIB_HEIGHT

cap = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_HEIGHT)
interior = s3d.at(s3d.cylinder("Interior", inner_radius * 2, inner_depth), z=0)
s3d.cut(cap, interior)
rib = s3d.at(s3d.tube("Rib", rib_outer_radius * 2, rib_inner_radius * 2, RIB_HEIGHT), z=rib_z)
s3d.join(cap, rib)
vent = s3d.at(s3d.cylinder("Vent", VENT_DIAMETER, CAP_HEIGHT), x=outer_radius - WALL_THICKNESS / 2, z=0, ry=90)
s3d.cut(cap, vent)
s3d.hole(cap, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_COUNT, mount_hole_radius))
s3d.chamfer(cap, CHAMFER_TOP, edges="top", angle=45)
