import sand3d as s3d

COVER_LENGTH = 80.0
COVER_WIDTH = 60.0
COVER_THICKNESS = 5.0
RIM_THICKNESS = 4.0
RIM_HEIGHT = 2.0
RIB_WIDTH = 8.0
RIB_DEPTH = 4.0
RIB_HEIGHT = 3.0
RIB_OFFSET_X = 12.0
RIB_OFFSET_Y = 12.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_X = 0.0
MOUNT_HOLE_Y = -COVER_WIDTH / 2 + 15.0
CHAMFER_SIZE = 0.5
LIP_FILLET_RADIUS = 0.5

cover = s3d.extrude("Cover", s3d.rect(COVER_LENGTH, COVER_WIDTH), COVER_THICKNESS)
rim_outer = s3d.extrude("RimOuter", s3d.rect(COVER_LENGTH, COVER_WIDTH), RIM_HEIGHT)
rim_inner = s3d.extrude("RimCavity", s3d.rect(COVER_LENGTH - 2 * RIM_THICKNESS, COVER_WIDTH - 2 * RIM_THICKNESS), RIM_HEIGHT)
rim = s3d.cut(rim_outer, rim_inner)
rim = s3d.at(rim, z=COVER_THICKNESS)
s3d.join(cover, rim)
rib_center_x = -COVER_LENGTH / 2 + RIM_THICKNESS + RIB_OFFSET_X + RIB_WIDTH / 2
rib_center_y = -COVER_WIDTH / 2 + RIM_THICKNESS + RIB_OFFSET_Y + RIB_DEPTH / 2
rib = s3d.extrude("UndersideRib", s3d.rect(RIB_WIDTH, RIB_DEPTH), RIB_HEIGHT)
rib = s3d.at(rib, x=rib_center_x, y=rib_center_y, z=-RIB_HEIGHT)
s3d.join(cover, rib)
s3d.hole(cover, MOUNT_HOLE_DIA, on=(MOUNT_HOLE_X, MOUNT_HOLE_Y))
s3d.chamfer(cover, min(CHAMFER_SIZE, LIP_FILLET_RADIUS), angle=25.0)