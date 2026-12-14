import sand3d as s3d

COVER_WIDTH = 80.0
COVER_HEIGHT = 60.0
COVER_THICKNESS = 5.0
VENT_RADIUS = 4.0
VENT_SPACING = 15.0
VENT_ROWS = 4
VENT_COLS = 5
OFFSET_X = 7.5
OFFSET_Y = 0.0
MOUNT_HOLE_DIA = 5.0
MOUNT_MARGIN = 8.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 2.0
RIB_SPACING = 12.0
RIB_COUNT = 3
CHAMFER_DIST = 1.0

cover = s3d.at(s3d.extrude("Cover", s3d.poly([(-39, -30), (39, -30), (40, -29), (40, 29), (39, 30), (-39, 30), (-40, 29), (-40, -29)]), COVER_THICKNESS), z=RIB_HEIGHT)
vent_frames = (s3d.grid(VENT_COLS, 1, VENT_SPACING).move(y=-22.5) + s3d.grid(VENT_COLS, 1, VENT_SPACING).move(x=OFFSET_X, y=-7.5) + s3d.grid(VENT_COLS, 1, VENT_SPACING).move(y=7.5) + s3d.grid(VENT_COLS, 1, VENT_SPACING).move(x=OFFSET_X, y=22.5))
s3d.hole(cover, VENT_RADIUS * 2, on=vent_frames)
mounts = s3d.grid(2, 2, COVER_WIDTH - 2 * MOUNT_MARGIN, COVER_HEIGHT - 2 * MOUNT_MARGIN)
s3d.hole(cover, MOUNT_HOLE_DIA, on=mounts)
rib_length = COVER_HEIGHT - 2 * MOUNT_MARGIN
rib = s3d.box("Rib", RIB_WIDTH, rib_length, RIB_HEIGHT)
rib_copies = s3d.at(rib, on=s3d.grid(RIB_COUNT, 1, RIB_SPACING).move(x=-COVER_WIDTH / 2 + 1.5 * RIB_SPACING))
s3d.join(cover, rib_copies)