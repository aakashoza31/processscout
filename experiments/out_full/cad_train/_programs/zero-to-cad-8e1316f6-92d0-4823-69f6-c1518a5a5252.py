import sand3d as s3d

HANDLE_LENGTH = 80.0
HANDLE_WIDTH = 30.0
HANDLE_HEIGHT = 20.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 4.0
RIB_MARGIN = 3.0
LOGO_WIDTH = 15.0
LOGO_HEIGHT = 8.0
LOGO_DEPTH = 1.5
MOUNTING_HOLE_DIA = 3.0
MOUNTING_HOLE_SPACING = 20.0
MOUNTING_HOLE_OFFSET = 10.0
THUMB_CUT_WIDTH = 20.0
THUMB_CUT_DEPTH = 6.0
THUMB_CUT_HEIGHT = 8.0

body = s3d.extrude("Handle", s3d.rect(HANDLE_LENGTH, HANDLE_WIDTH, r=FILLET_RADIUS), HANDLE_HEIGHT)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top")
rib_x = HANDLE_LENGTH / 2 - RIB_MARGIN - RIB_WIDTH / 2
rib = s3d.box("Rib", RIB_WIDTH, HANDLE_WIDTH - 2 * RIB_MARGIN, RIB_HEIGHT)
rib = s3d.fillet(rib, 0.5)
rib = s3d.at(rib, x=-rib_x, z=HANDLE_HEIGHT)
rib2 = s3d.at(s3d.copy(rib), x=rib_x)
s3d.join(body, rib, rib2)
thumb = s3d.box("ThumbRecess", THUMB_CUT_WIDTH, THUMB_CUT_HEIGHT, THUMB_CUT_DEPTH + RIB_HEIGHT)
thumb = s3d.fillet(thumb, 0.8)
thumb = s3d.at(thumb, y=HANDLE_WIDTH / 2 - THUMB_CUT_WIDTH / 2, z=HANDLE_HEIGHT + RIB_HEIGHT - (THUMB_CUT_DEPTH + RIB_HEIGHT))
s3d.cut(body, thumb)
hole_frames = [s3d.Frame((0, -MOUNTING_HOLE_OFFSET, -MOUNTING_HOLE_SPACING / 2), normal=(1, 0, 0)), s3d.Frame((0, MOUNTING_HOLE_OFFSET, -MOUNTING_HOLE_SPACING / 2), normal=(1, 0, 0)), s3d.Frame((0, -MOUNTING_HOLE_OFFSET, MOUNTING_HOLE_SPACING / 2), normal=(1, 0, 0)), s3d.Frame((0, MOUNTING_HOLE_OFFSET, MOUNTING_HOLE_SPACING / 2), normal=(1, 0, 0))]
s3d.hole(body, MOUNTING_HOLE_DIA, on=hole_frames)