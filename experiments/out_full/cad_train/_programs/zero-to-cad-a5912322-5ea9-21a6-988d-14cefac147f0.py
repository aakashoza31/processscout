import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 20.0
MOUNT_HEIGHT = 15.0
PENTAGON_RADIUS = 5.0
PENTAGON_OFFSET_RADIUS = (OUTER_RADIUS + INNER_RADIUS) / 2.0
CHAMFER_SIZE = 1.0

base = s3d.extrude("base", s3d.circle(OUTER_RADIUS * 2), MOUNT_HEIGHT)
s3d.hole(base, INNER_RADIUS * 2)
s3d.chamfer(base, CHAMFER_SIZE, edges="all", angle=30.0)
cut_frame = s3d.Frame((0, 0, MOUNT_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1))
cutter = s3d.extrude("pentagon cutter", s3d.polygon(5, PENTAGON_RADIUS), MOUNT_HEIGHT * 2, on=cut_frame.offset(PENTAGON_OFFSET_RADIUS))
s3d.cut(base, s3d.at(cutter, on=s3d.ring(8, PENTAGON_OFFSET_RADIUS, on=cut_frame)))
