import sand3d as s3d

SIDE = 40.0
BASE_HEIGHT = 12.0
GROOVE_DEPTH = 3.0
GROOVE_BOTTOM_WIDTH = 5.0
GROOVE_TOP_WIDTH = 11.0
MOUNT_HOLE_RADIUS = 2.0
MOUNT_HOLE_OFFSET = 5.0
MID_HOLE_RADIUS = 2.05
CENTER_HOLE_RADIUS = 3.15
COUNTERBORE_RADIUS = 5.0
COUNTERBORE_DEPTH = 7.0
EDGE_FILLET = 0.25

part = s3d.box("Part", SIDE, SIDE, BASE_HEIGHT)
groove_profile = s3d.poly([(-GROOVE_TOP_WIDTH / 2, 0), (-GROOVE_BOTTOM_WIDTH / 2, -GROOVE_DEPTH), (GROOVE_BOTTOM_WIDTH / 2, -GROOVE_DEPTH), (GROOVE_TOP_WIDTH / 2, 0)])
groove_tool = s3d.at(s3d.extrude("Groove tool", groove_profile, SIDE + 2), x=0, y=SIDE + 1, z=BASE_HEIGHT, rx=90)
part = s3d.cut(part, groove_tool)
s3d.hole(part, 2 * MOUNT_HOLE_RADIUS, on=s3d.grid(2, 2, SIDE - 2 * MOUNT_HOLE_OFFSET, SIDE - 2 * MOUNT_HOLE_OFFSET))
s3d.hole(part, 2 * MID_HOLE_RADIUS, on=s3d.grid(2, 1, SIDE - 2 * MOUNT_HOLE_OFFSET).move(y=0))
s3d.hole(part, 2 * CENTER_HOLE_RADIUS, on=(0, 0))
s3d.hole(part, 2 * CENTER_HOLE_RADIUS, cbore=(2 * COUNTERBORE_RADIUS, COUNTERBORE_DEPTH), on=(0, 0))
s3d.fillet(part, EDGE_FILLET, edges="all")