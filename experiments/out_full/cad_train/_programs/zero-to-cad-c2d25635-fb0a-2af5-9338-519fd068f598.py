import sand3d as s3d

COVER_WIDTH = 80.0
COVER_DEPTH = 60.0
COVER_THICKNESS = 8.0
WALL_THICKNESS = 4.0
CORNER_RADIUS = 5.0
PORT_WIDTH = 30.0
PORT_HEIGHT = 20.0
PORT_DEPTH = 3.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET_X = 20.0
MOUNT_HOLE_OFFSET_Y = 15.0
CHAMFER_DIST = 1.0
FILLET_RADIUS = 2.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_SPACING = 15.0
RIB_THICKNESS = 2.0

cover = s3d.extrude("Cover", s3d.rect(COVER_WIDTH, COVER_DEPTH, r=FILLET_RADIUS), COVER_THICKNESS)
s3d.chamfer(cover, CHAMFER_DIST, edges="top")
s3d.pocket(cover, s3d.rect(PORT_WIDTH, PORT_HEIGHT), depth=PORT_DEPTH)
s3d.hole(cover, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, COVER_WIDTH - 2 * MOUNT_HOLE_OFFSET_X, COVER_DEPTH - 2 * MOUNT_HOLE_OFFSET_Y))
rib_count = 4
rib_center_x = -COVER_WIDTH / 2 + WALL_THICKNESS + RIB_SPACING / 2 + (rib_count - 1) * RIB_SPACING / 2
rib_frames = s3d.grid(rib_count, 1, RIB_SPACING).move(x=rib_center_x)
ribs = s3d.at(s3d.extrude("Ribs", s3d.rect(RIB_WIDTH, COVER_DEPTH - 2 * WALL_THICKNESS), RIB_THICKNESS), on=rib_frames, z=COVER_THICKNESS - RIB_THICKNESS)
s3d.join(cover, ribs)
back_rib = s3d.box("Back rib", RIB_HEIGHT, RIB_THICKNESS, COVER_WIDTH - 2 * WALL_THICKNESS)
back_rib = s3d.at(back_rib, x=COVER_THICKNESS / 2, y=-COVER_DEPTH / 2 + WALL_THICKNESS - RIB_THICKNESS / 2, z=-(COVER_WIDTH - 2 * WALL_THICKNESS) / 2)
s3d.join(cover, back_rib)