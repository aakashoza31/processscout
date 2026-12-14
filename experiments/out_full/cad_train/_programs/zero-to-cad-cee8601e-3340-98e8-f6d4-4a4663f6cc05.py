import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
POCKET_LEN = PLATE_LENGTH * 0.6
POCKET_WID = PLATE_WIDTH * 0.4
POCKET_DEPTH = PLATE_THICKNESS * 0.5
NOTCH_LEN = PLATE_LENGTH * 0.2
NOTCH_WID = PLATE_WIDTH * 0.1
NOTCH_DEPTH = PLATE_THICKNESS * 0.3
RIB_HEIGHT = 4.0
RIB_THICK = 5.0
RIB_SPACING = 12.0
HOLE_DIA = 4.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
CHAMFER_DIST = 0.5

def notch_tool(x):
    return s3d.at(s3d.box("Notch cutter", NOTCH_LEN, NOTCH_WID, NOTCH_DEPTH), x=x, z=RIB_HEIGHT + PLATE_THICKNESS / 2 - NOTCH_DEPTH / 2)

base = s3d.at(s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), z=RIB_HEIGHT)
pocket = s3d.at(s3d.box("Pocket cutter", POCKET_LEN, POCKET_WID, POCKET_DEPTH), z=RIB_HEIGHT + PLATE_THICKNESS / 2 - POCKET_DEPTH / 2)
base = s3d.cut(base, pocket)
base = s3d.cut(base, notch_tool(PLATE_LENGTH / 2 - NOTCH_LEN / 2), notch_tool(-PLATE_LENGTH / 2 + NOTCH_LEN / 2))
ribs = s3d.at(s3d.box("Rib", RIB_THICK, PLATE_WIDTH, RIB_HEIGHT), on=s3d.grid(4, 1, RIB_THICK + RIB_SPACING), z=0)
base = s3d.join(base, ribs)
base = s3d.hole(base, HOLE_DIA, on=s3d.grid(3, 3, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=-PLATE_LENGTH / 2 + HOLE_SPACING_X / 2, y=-PLATE_WIDTH / 2 + HOLE_SPACING_Y / 2))
base = s3d.chamfer(base, CHAMFER_DIST, edges="side")