import sand3d as s3d

HUB_RADIUS = 28.0
HUB_HEIGHT = 8.0
BODY_DIAMETER = 60.0
BODY_THICKNESS = 12.0
WALL_THICKNESS = 5.0
TRI_HOLE_SIDE = 8.0
TRI_HOLE_RADIUS_OFFSET = 25.0
NUM_TRI_HOLES = 6
CHAMFER_LEN = 1.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_LENGTH = 20.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 30.0

outer_radius = BODY_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
hub_z = (BODY_THICKNESS - HUB_HEIGHT) / 2
rib_offset = outer_radius - WALL_THICKNESS / 2
cutter_depth = BODY_THICKNESS * 2

body = s3d.revolve("BodyShell", [(outer_radius, 0), (inner_radius, 0), (inner_radius, BODY_THICKNESS - CHAMFER_LEN), (inner_radius + CHAMFER_LEN, BODY_THICKNESS), (outer_radius - CHAMFER_LEN, BODY_THICKNESS), (outer_radius, BODY_THICKNESS - CHAMFER_LEN)])
hub = s3d.at(s3d.cylinder("Hub", HUB_RADIUS * 2, HUB_HEIGHT), z=hub_z)
s3d.join(body, hub)

tri_tool = s3d.extrude("TriHoleCutter", s3d.polygon(3, TRI_HOLE_SIDE), cutter_depth)
tri_frames = s3d.ring(NUM_TRI_HOLES, TRI_HOLE_RADIUS_OFFSET).turn(rz=90)
s3d.cut(body, s3d.at(tri_tool, on=tri_frames))

rib = s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT)
rib = s3d.at(rib, x=rib_offset, z=(BODY_THICKNESS - RIB_HEIGHT) / 2)
rib_opposite = s3d.transform(s3d.copy(rib), mirror="x")
rib_y = s3d.transform(s3d.copy(rib), rz=90)
rib_y_opposite = s3d.transform(s3d.copy(rib_y), mirror="x")
s3d.join(body, rib, rib_opposite, rib_y, rib_y_opposite)

s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))