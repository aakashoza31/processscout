import sand3d as s3d

COVER_LENGTH = 90.0
COVER_WIDTH = 70.0
COVER_THICKNESS = 8.0
VENT_WIDTH = 12.0
VENT_HEIGHT = 6.0
VENT_SPACING_X = 15.0
VENT_SPACING_Y = 12.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 6.0
MOUNTING_HOLE_DIA = 4.0
MOUNTING_HOLE_OFFSET = 6.0
BOSS_DIA = 20.0
BOSS_HEIGHT = 5.0

cover = s3d.extrude("cover", s3d.rect(COVER_LENGTH, COVER_WIDTH, r=FILLET_RADIUS), COVER_THICKNESS)
s3d.chamfer(cover, CHAMFER_DISTANCE, edges="bottom")
top = cover.face("top")
vent_frames = (
    s3d.grid(3, 1, VENT_SPACING_X, on=top).move(x=-6.0, y=-21.0),
    s3d.grid(4, 1, VENT_SPACING_X, on=top).move(x=-6.0, y=-9.0),
    s3d.grid(3, 1, VENT_SPACING_X, on=top).move(x=-6.0, y=3.0),
    s3d.grid(3, 1, VENT_SPACING_X, on=top).move(x=-6.0, y=15.0),
)
vent_frames = sum((list(frames) for frames in vent_frames), [])
s3d.pocket(cover, s3d.rect(VENT_WIDTH, VENT_HEIGHT), depth=COVER_THICKNESS, on=vent_frames)
s3d.hole(cover, MOUNTING_HOLE_DIA, on=[(39.0, 29.0), (-39.0, 29.0), (39.0, -29.0), (-39.0, -29.0)])