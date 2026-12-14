import sand3d as s3d
PLATE_WIDTH = 80.0
PLATE_DEPTH = 40.0
PLATE_THICKNESS = 8.0
SOCKET_DIAMETER = 12.0
SOCKET_DEPTH = 6.0
THREAD_HOLE_DIA = 5.0
THREAD_HOLE_DEPTH = 6.0
INSERT_OUTER_DIA = 6.0
INSERT_HEIGHT = 8.0
VENT_WIDTH = 4.0
VENT_LENGTH = 10.0
VENT_OFFSET = 2.0
SOCKET_SPACING_X = 20.0
SOCKET_SPACING_Y = 20.0
ROWS = 2
COLS = 3
CHAMFER_SIZE = 0.8
plate = s3d.at(s3d.box("Plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS), z=-PLATE_THICKNESS/2)
cutter_depth = PLATE_THICKNESS/2
cavity = s3d.at(s3d.cylinder("Socket cavity", SOCKET_DIAMETER, cutter_depth), z=-cutter_depth)
vent = s3d.at(s3d.extrude("Vent cutter", s3d.rect(VENT_WIDTH, VENT_LENGTH), cutter_depth), x=SOCKET_DIAMETER/2+VENT_WIDTH/2, y=VENT_OFFSET+VENT_LENGTH/2, z=-cutter_depth)
cutter = s3d.join(cavity, vent)
frames = s3d.grid(COLS, ROWS, SOCKET_SPACING_X, SOCKET_SPACING_Y).move(x=-SOCKET_SPACING_X/2)
s3d.cut(plate, s3d.at(s3d.copy(cutter), on=frames))
inserts = s3d.at(s3d.cylinder("Insert", INSERT_OUTER_DIA, 2*INSERT_HEIGHT), on=frames, z=-PLATE_THICKNESS/2)
s3d.join(plate, inserts)
s3d.delete(cutter)