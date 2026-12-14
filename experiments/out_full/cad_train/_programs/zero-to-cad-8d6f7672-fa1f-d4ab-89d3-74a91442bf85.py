import sand3d as s3d

HUB_RADIUS = 20.0
OUTER_RADIUS = 45.0
LENGTH = 80.0
SHELL_THICKNESS = 2.0
RIB_WIDTH = 4.0
RIB_HEIGHT = LENGTH * 0.8
RIB_COUNT = 8
HOLE_DIAMETER = 5.0
HOLE_COUNT = 6
CHAMFER_DISTANCE = 2.0

INNER_RADIUS = OUTER_RADIUS - SHELL_THICKNESS
HOLE_RADIUS = HOLE_DIAMETER / 2
RIB_CENTER_Z = LENGTH / 2
HOLE_CENTER_RADIUS = OUTER_RADIUS - SHELL_THICKNESS / 2

base = s3d.cylinder("outer", 2 * OUTER_RADIUS, LENGTH)
inner = s3d.cylinder("inner", 2 * INNER_RADIUS, LENGTH)
s3d.cut(base, inner)

rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, LENGTH)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, INNER_RADIUS), z=RIB_CENTER_Z)
s3d.join(base, ribs)

holes = s3d.cylinder("hole", HOLE_DIAMETER, LENGTH)
holes = s3d.at(holes, on=s3d.ring(HOLE_COUNT, HOLE_CENTER_RADIUS), z=RIB_CENTER_Z)
s3d.cut(base, holes)

upper_notch = s3d.box("chamfer_cut", 2 * OUTER_RADIUS, CHAMFER_DISTANCE, CHAMFER_DISTANCE)
upper_notch = s3d.at(upper_notch, z=LENGTH - CHAMFER_DISTANCE / 2)
lower_notch = s3d.box("chamfer_cut", 2 * OUTER_RADIUS, CHAMFER_DISTANCE, CHAMFER_DISTANCE)
lower_notch = s3d.at(lower_notch, z=CHAMFER_DISTANCE / 2)
s3d.cut(base, upper_notch, lower_notch)
