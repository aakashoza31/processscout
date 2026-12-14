import sand3d as s3d

HUB_RADIUS = 45.0
HUB_WIDTH = 20.0
BORE_DIAMETER = 30.0
SPLINE_COUNT = 12
SPLINE_DEPTH = 8.0
CHAMFER_SIZE = 1.0
SPLIT_ANGLE = 30.0
SPLIT_GAP = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_RADIUS = 35.0
CUTTER_EXTRA_DEPTH = 2.0
SPLINE_EXTRUSION = 2.0

hub = s3d.at(s3d.cylinder("SplitGearHub", HUB_RADIUS * 2, HUB_WIDTH), z=10)
s3d.hole(hub, BORE_DIAMETER)
spline = s3d.extrude("Spline", s3d.rect(SPLINE_DEPTH, SPLINE_EXTRUSION), HUB_WIDTH)
spline = s3d.at(spline, y=-SPLINE_EXTRUSION / 2)
s3d.join(hub, s3d.at(spline, on=s3d.ring(SPLINE_COUNT, BORE_DIAMETER / 2 + SPLINE_DEPTH / 2)))
s3d.hole(hub, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))
split_tool = s3d.box("SplitCutter", SPLIT_GAP * 2, HUB_RADIUS + 1, HUB_RADIUS * 2)
split_tool = s3d.at(split_tool, x=HUB_RADIUS / 2, z=-46, rz=SPLIT_ANGLE / 2)
s3d.cut(hub, split_tool)
s3d.chamfer(hub, CHAMFER_SIZE, angle=60)
