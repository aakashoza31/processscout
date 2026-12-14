import sand3d as s3d

OUTER_DIAMETER = 100.0
INNER_DIAMETER = 60.0
THICKNESS = 10.0
COUNTERSINK_ANGLE = 82.0
SCREW_DIAMETER = 8.0
COUNTERSINK_DEPTH = THICKNESS * 0.8
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_COUNT = 4
RIB_HEIGHT = 2.0
RIB_WIDTH = 3.0
CHAMFER_SIZE = 0.5

outer_radius = OUTER_DIAMETER / 2.0
inner_radius = INNER_DIAMETER / 2.0
mount_radius = (inner_radius + outer_radius) / 2.0
groove_outer_radius = outer_radius - GROOVE_WIDTH / 2.0
groove_inner_radius = groove_outer_radius - GROOVE_WIDTH

base = s3d.cylinder("Base", OUTER_DIAMETER, THICKNESS)
groove_tool = s3d.tube("Groove", groove_outer_radius * 2, groove_inner_radius * 2, GROOVE_DEPTH)
groove_tool = s3d.at(groove_tool, z=THICKNESS - GROOVE_DEPTH)
s3d.cut(base, groove_tool)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, mount_radius))
rib = s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT)
rib = s3d.at(rib, x=inner_radius - RIB_WIDTH / 2.0, z=THICKNESS)
s3d.join(base, rib)
s3d.chamfer(base, CHAMFER_SIZE, angle=30.0)