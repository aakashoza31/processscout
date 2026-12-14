import sand3d as s3d

BODY_WIDTH = 60
BODY_HEIGHT = 30
BODY_DEPTH = 15
WALL_THICKNESS = 2
GRIP_FILLET_RADIUS = 5
GUIDE_CYL_RADIUS = 4
GUIDE_CYL_LENGTH = 12
SLIDE_GROOVE_WIDTH = 8
SLIDE_GROOVE_DEPTH = 3
MOUNT_HOLE_DIA = 3
MOUNT_HOLE_OFFSET = 10
CHAMFER_SIZE = 0.5
RIB_WIDTH = 2 * GUIDE_CYL_RADIUS + 2
RIB_HEIGHT = 4
RIB_DEPTH = 2

outline = s3d.poly([(-29.5, -15), (25, -15), s3d.arc(center=(25, -10), r=5, start=-90, end=0), s3d.arc(center=(25, 10), r=5, start=0, end=90), (-29.5, 15), (-30, 14.5), (-30, -14.5)])
body = s3d.extrude("body", outline, BODY_DEPTH)
s3d.chamfer(body, CHAMFER_SIZE, angle=45)
guide = s3d.at(s3d.cylinder("guide_cylinder", 2 * GUIDE_CYL_RADIUS, GUIDE_CYL_LENGTH), z=BODY_DEPTH)
rib = s3d.at(s3d.box("alignment_rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH), z=BODY_DEPTH)
s3d.join(body, guide, rib)
groove = s3d.at(s3d.box("sliding_groove", BODY_WIDTH + SLIDE_GROOVE_WIDTH, SLIDE_GROOVE_WIDTH, SLIDE_GROOVE_DEPTH), z=0)
s3d.cut(body, groove)
hole_depth = BODY_DEPTH + WALL_THICKNESS
side_hole_y = BODY_HEIGHT / 2 - MOUNT_HOLE_OFFSET
hole_z_high = BODY_DEPTH / 2 + side_hole_y
hole_z_low = BODY_DEPTH / 2 - side_hole_y
for side in (-1, 1):
    for hole_z in (hole_z_high, hole_z_low):
        cutter = s3d.at(s3d.cylinder("mount_hole_tool", MOUNT_HOLE_DIA, hole_depth), x=side * (BODY_WIDTH / 2 - hole_depth / 2), z=hole_z, ry=90)
        s3d.cut(body, cutter)