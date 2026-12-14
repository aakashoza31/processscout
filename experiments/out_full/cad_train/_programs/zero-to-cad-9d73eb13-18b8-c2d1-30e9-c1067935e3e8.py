import sand3d as s3d

COVER_LENGTH = 80
COVER_WIDTH = 60
COVER_THICKNESS = 8
TAB_LENGTH = 15
TAB_HEIGHT = 10
VENT_DIAMETER = 8
VENT_SPACING_X = 20
VENT_SPACING_Y = 20
VENT_ROWS = 3
VENT_COLS = 4
BEVEL_DISTANCE = 0.8
MOUNT_HOLE_DIAMETER = 5
RIB_HEIGHT = 2
RIB_THICKNESS = 3

base = s3d.extrude("base", s3d.poly([
    (-COVER_LENGTH / 2 - TAB_LENGTH / 2, -COVER_WIDTH / 2),
    (COVER_LENGTH / 2 - TAB_LENGTH / 2, -COVER_WIDTH / 2),
    (COVER_LENGTH / 2 - TAB_LENGTH / 2, COVER_WIDTH / 2 - TAB_HEIGHT),
    (COVER_LENGTH / 2 + TAB_LENGTH / 2, COVER_WIDTH / 2 - TAB_HEIGHT),
    (COVER_LENGTH / 2 + TAB_LENGTH / 2, COVER_WIDTH / 2),
    (COVER_LENGTH / 2 - TAB_LENGTH / 2, COVER_WIDTH / 2),
    (-COVER_LENGTH / 2 - TAB_LENGTH / 2, COVER_WIDTH / 2),
], chamfer=BEVEL_DISTANCE), COVER_THICKNESS)

rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, RIB_HEIGHT), z=COVER_THICKNESS)
ribs = s3d.at(rib, on=s3d.grid(VENT_COLS + 1, VENT_ROWS + 1,
                               COVER_LENGTH / (VENT_COLS + 1),
                               COVER_WIDTH / (VENT_ROWS + 1)).move(x=-TAB_LENGTH / 2))
s3d.join(base, ribs)

vent_frames = (s3d.grid(VENT_COLS, 1, VENT_SPACING_X).move(y=-VENT_SPACING_Y).move(x=-TAB_LENGTH / 2) +
               s3d.grid(VENT_COLS, 1, VENT_SPACING_X).move(y=-TAB_LENGTH / 2).move(x=VENT_SPACING_X / 2 - TAB_LENGTH / 2) +
               s3d.grid(VENT_COLS, 1, VENT_SPACING_X).move(y=VENT_SPACING_Y).move(x=-TAB_LENGTH / 2))
s3d.hole(base, VENT_DIAMETER, depth=COVER_THICKNESS + RIB_HEIGHT + 2, on=vent_frames)
s3d.hole(base, MOUNT_HOLE_DIAMETER, depth=COVER_THICKNESS + RIB_HEIGHT + 2,
         on=[s3d.Frame((COVER_LENGTH / 2, COVER_WIDTH / 2 - TAB_HEIGHT / 2, 0)),
             s3d.Frame((COVER_LENGTH / 2, -COVER_WIDTH / 2 + TAB_HEIGHT / 2, 0))])