import sand3d as s3d
COVER_WIDTH = 100.0
COVER_HEIGHT = 60.0
COVER_THICKNESS = 5.0
EDGE_CHAMFER = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_MARGIN = 8.0
VENT_DIA = 6.0
VENT_PITCH_X = 12.0
VENT_PITCH_Y = 10.0
VENT_ROWS = 4
VENT_COLS = 7
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING = 20.0
plate = s3d.at(s3d.extrude("plate", s3d.rect(COVER_WIDTH, COVER_HEIGHT), COVER_THICKNESS), z=RIB_HEIGHT)
s3d.chamfer(plate, EDGE_CHAMFER, angle=30)
s3d.hole(plate, MOUNT_HOLE_DIA, on=[(MOUNT_MARGIN, MOUNT_MARGIN)])
s3d.hole(plate, VENT_DIA, on=[(14.0, 15.0), (26.0, 15.0), (38.0, 15.0), (50.0, 15.0)])
s3d.hole(plate, VENT_DIA, on=[(20.0, 25.0), (32.0, 25.0), (44.0, 25.0)])
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, COVER_HEIGHT, RIB_HEIGHT), on=s3d.grid(5, 1, RIB_SPACING))
s3d.join(plate, ribs)