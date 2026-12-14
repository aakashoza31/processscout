import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 5.0
PANEL_EDGE_CHAMFER = 1.0
SOCKET_WIDTH = 12.0
SOCKET_DEPTH = 12.0
SOCKET_SLOT_WIDTH = 2.0
SOCKET_PITCH_X = 18.0
SOCKET_PITCH_Y = 18.0
SOCKET_COLS = 4
SOCKET_ROWS = 3
RIB_WIDTH = 8.0
RIB_DEPTH = 6.0
RIB_HEIGHT = 3.0
RIB_PITCH_X = 20.0
RIB_PITCH_Y = 20.0
RIB_COLS = 2
RIB_ROWS = 2

panel = s3d.extrude("panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, chamfer=PANEL_EDGE_CHAMFER), PANEL_THICKNESS)
corner_size = (SOCKET_WIDTH - SOCKET_SLOT_WIDTH) / 2
corner_offset = SOCKET_SLOT_WIDTH / 2 + corner_size / 2
socket_centres = s3d.grid(SOCKET_COLS, SOCKET_ROWS, SOCKET_PITCH_X, SOCKET_PITCH_Y).move(x=PANEL_WIDTH / 2, y=PANEL_HEIGHT / 2)
s3d.pocket(panel, s3d.rect(corner_size, corner_size), on=socket_centres.move(x=-corner_offset, y=-corner_offset, z=PANEL_THICKNESS))
s3d.pocket(panel, s3d.rect(corner_size, corner_size), on=socket_centres.move(x=-corner_offset, y=corner_offset, z=PANEL_THICKNESS))
s3d.pocket(panel, s3d.rect(corner_size, corner_size), on=socket_centres.move(x=corner_offset, y=-corner_offset, z=PANEL_THICKNESS))
s3d.pocket(panel, s3d.rect(corner_size, corner_size), on=socket_centres.move(x=corner_offset, y=corner_offset, z=PANEL_THICKNESS))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), on=s3d.grid(RIB_COLS, RIB_ROWS, RIB_PITCH_X, RIB_PITCH_Y), z=PANEL_THICKNESS)
s3d.join(panel, ribs)