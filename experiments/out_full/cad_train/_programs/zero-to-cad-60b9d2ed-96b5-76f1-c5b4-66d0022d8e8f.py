import sand3d as s3d

OUTER_RADIUS = 30
INNER_RADIUS = 10
LIP_THICKNESS = 5
LIP_HEIGHT = 10
FLANGE_THICKNESS = 4
CENTRAL_HOLE_DIA = 12
MOUNT_HOLE_DIA = 4
MOUNT_SPACING = 40
RIB_WIDTH = 6
RIB_HEIGHT = 2
POCKET_WIDTH = 12
POCKET_DEPTH = 6
CHAMFER_SIZE = 0.8

body = s3d.cylinder("Part", OUTER_RADIUS * 2, FLANGE_THICKNESS)
upper = s3d.at(s3d.cylinder("Upper annulus", (OUTER_RADIUS - LIP_THICKNESS) * 2, LIP_HEIGHT), z=FLANGE_THICKNESS)
s3d.hole(upper, INNER_RADIUS * 2)
s3d.join(body, upper)
s3d.hole(body, CENTRAL_HOLE_DIA)
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_SPACING))
rib_center_x = OUTER_RADIUS - LIP_THICKNESS / 2
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT), x=rib_center_x, z=FLANGE_THICKNESS + LIP_HEIGHT)
s3d.join(body, rib)
pocket = s3d.at(s3d.box("Pocket cutter", POCKET_WIDTH, POCKET_DEPTH, POCKET_DEPTH + FLANGE_THICKNESS), x=rib_center_x, z=FLANGE_THICKNESS + LIP_HEIGHT + RIB_HEIGHT - (POCKET_DEPTH + FLANGE_THICKNESS) / 2)
s3d.cut(body, pocket)
s3d.chamfer(body, CHAMFER_SIZE, angle=30)