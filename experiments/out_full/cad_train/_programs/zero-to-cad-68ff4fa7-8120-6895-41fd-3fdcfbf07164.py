import sand3d as s3d

HANDLE_LENGTH = 80.0
HANDLE_OUTER_DIA = 30.0
HANDLE_WALL_THICKNESS = 4.0
POCKET_LENGTH = 30.0
POCKET_WIDTH = 10.0
POCKET_DEPTH = 6.0
CLEARANCE_HOLE_DIAMETER = 4.0
CLEARANCE_HOLE_SPACING_Y = 12.0
CLEARANCE_HOLE_SPACING_Z = 18.0
CHAMFER_SIZE = 0.8
RIB_HEIGHT = 3.0
RIB_WIDTH = 6.0
RIB_LENGTH = 40.0
RIB_OVERLAP = 0.5

handle = s3d.cylinder("Handle", HANDLE_OUTER_DIA, HANDLE_LENGTH)
s3d.chamfer(handle, CHAMFER_SIZE, edges="bottom")
s3d.pocket(handle, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH,
           on=s3d.Frame((HANDLE_OUTER_DIA / 2, 0, HANDLE_LENGTH / 2), normal=(-1, 0, 0)))
hole_frames = s3d.grid(2, 2, CLEARANCE_HOLE_SPACING_Y, CLEARANCE_HOLE_SPACING_Z,
                       on=s3d.Frame((HANDLE_OUTER_DIA / 2 - (HANDLE_WALL_THICKNESS + 2.0) / 2, 0, HANDLE_LENGTH / 2),
                                    normal=(1, 0, 0), up=(0, 0, 1)))
s3d.hole(handle, CLEARANCE_HOLE_DIAMETER, depth=HANDLE_WALL_THICKNESS + 2.0, on=hole_frames)
rib = s3d.box("Rib", RIB_HEIGHT, RIB_WIDTH, RIB_LENGTH)
rib = s3d.at(rib, x=HANDLE_OUTER_DIA / 2 - RIB_HEIGHT / 2 + RIB_OVERLAP,
             z=(HANDLE_LENGTH - RIB_LENGTH) / 2)
s3d.join(handle, rib)