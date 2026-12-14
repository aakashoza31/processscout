import sand3d as s3d

OUTER_DIAMETER = 80.0
THICKNESS = 20.0
WALL_THICKNESS = 8.0
GROOVE_WIDTH = 3.0
GROOVE_DEPTH = 2.5
HOLE_DIAMETER = 10.0
CHAMFER_DISTANCE = 2.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
RIB_COUNT = 6
MATERIAL_CLEARANCE = 0.5

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
groove_radius = inner_radius - GROOVE_WIDTH
groove_start_z = THICKNESS - GROOVE_DEPTH
ring = s3d.revolve("Ring", [(inner_radius, 0), (outer_radius, 0), (outer_radius, THICKNESS - CHAMFER_DISTANCE), (outer_radius - CHAMFER_DISTANCE, THICKNESS), (groove_radius + CHAMFER_DISTANCE, THICKNESS), (groove_radius, THICKNESS - CHAMFER_DISTANCE), (groove_radius, groove_start_z), (inner_radius, groove_start_z)])
ring = s3d.at(ring, z=THICKNESS / 2)
rib_center_radius = outer_radius + RIB_HEIGHT / 2 - 0.1
rib = s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, THICKNESS)
rib_frames = s3d.ring(RIB_COUNT, rib_center_radius, start=90).turn(rz=-90)
ribs = s3d.at(rib, on=rib_frames)
s3d.join(ring, ribs)