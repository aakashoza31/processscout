import sand3d as s3d

BASE_LEN = 80.0
BASE_WID = 60.0
BASE_THK = 5.0
FRAME_OUTER_LEN = 70.0
FRAME_OUTER_WID = 50.0
FRAME_HEIGHT = 8.0
FRAME_THK = 3.0
CORNER_FILLET = 1.0
BOTTOM_CHAMFER = 0.5
RIB_HEIGHT = 4.0
RIB_WIDTH = 5.0
RIB_SPACING = 20.0
HOLE_DIA = 4.5
HOLE_OFFSET_FROM_EDGE = 5.0

base = s3d.box("Base", BASE_LEN, BASE_WID, BASE_THK)
s3d.chamfer(base, BOTTOM_CHAMFER, edges="bottom")
outer = s3d.at(s3d.extrude("Frame", s3d.rect(FRAME_OUTER_LEN, FRAME_OUTER_WID, r=CORNER_FILLET), FRAME_HEIGHT), z=BASE_THK)
s3d.join(base, outer)
inner = s3d.at(s3d.extrude("Cavity", s3d.rect(FRAME_OUTER_LEN - 2 * FRAME_THK, FRAME_OUTER_WID - 2 * FRAME_THK, r=CORNER_FILLET), FRAME_HEIGHT), z=BASE_THK)
s3d.cut(base, inner)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(3, 1, FRAME_OUTER_LEN / 2 - RIB_SPACING), z=BASE_THK)
s3d.join(base, ribs)
