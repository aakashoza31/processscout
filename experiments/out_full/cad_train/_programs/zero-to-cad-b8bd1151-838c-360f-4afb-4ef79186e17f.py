import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 8.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 12.0
RIB_SPACING = 14.0
UNDERCUT_DEPTH = 4.0
BLIND_HOLE_DIA = 5.0
BLIND_HOLE_DEPTH = PLATE_THICKNESS - 2.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
EDGE_CHAMFER = 1.0
RIB_CHAMFER = 0.5

SLOT_W = PLATE_LENGTH * 0.4
SLOT_H = PLATE_WIDTH * 0.2
SLOT_CENTER_LENGTH = SLOT_W - SLOT_H
RIB_MARGIN = RIB_SPACING / 2
HOLE_MARGIN = HOLE_SPACING_X / 2
TOP_Z = PLATE_THICKNESS + RIB_HEIGHT

base = s3d.box("base", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
slot_tool = s3d.extrude("slot", s3d.slot(SLOT_W, SLOT_H), PLATE_THICKNESS)
s3d.cut(base, slot_tool)
s3d.chamfer(base, EDGE_CHAMFER, angle=20)

def rib():
    ob = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT)
    s3d.chamfer(ob, RIB_CHAMFER, angle=20)
    s3d.hole(ob, RIB_WIDTH * 0.3)
    return ob

rib_frames = s3d.grid(7, 6, RIB_SPACING, RIB_SPACING).move(x=-1, y=0.5)
ribs = s3d.at(rib(), on=rib_frames)
s3d.join(base, ribs)
undercut_tool = s3d.box("undercut", RIB_WIDTH, RIB_HEIGHT, UNDERCUT_DEPTH)
undercut_tool = s3d.at(undercut_tool, on=rib_frames)
s3d.cut(base, undercut_tool)

hole_frames = s3d.grid(5, 4, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=-40, y=-30)
s3d.hole(base, BLIND_HOLE_DIA, depth=BLIND_HOLE_DEPTH, on=hole_frames.move(z=TOP_Z))