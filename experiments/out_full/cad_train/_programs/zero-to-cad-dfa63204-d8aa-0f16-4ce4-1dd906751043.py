import sand3d as s3d
LENGTH = 80.0
WIDTH = 60.0
PLATE_THK = 5.0
INNER_W = 40.0
INNER_H = 30.0
LIP_HEIGHT = 4.0
LIP_OVERHANG = 2.0
LIP_OVERLAP = 0.5
CHAMFER_DIST = 0.5
VENT_SLOT_W = 5.0
VENT_SLOT_H = 12.0
VENT_SPACING_X = 12.0
VENT_SPACING_Y = 15.0
VENT_COLS = 5
VENT_ROWS = 3
VENT_DEPTH = PLATE_THK
LIP_OUTER_W = LENGTH + 2 * LIP_OVERHANG
LIP_OUTER_H = WIDTH + 2 * LIP_OVERHANG
LIP_BOTTOM = PLATE_THK - LIP_OVERLAP
LIP_TOTAL_HEIGHT = LIP_HEIGHT + LIP_OVERLAP
CUTTER_EXTRA = PLATE_THK
CUTTER_HEIGHT = PLATE_THK + 2 * CUTTER_EXTRA
base = s3d.extrude("Base", s3d.rect(LENGTH, WIDTH, chamfer=CHAMFER_DIST), PLATE_THK)
pocket_tool = s3d.extrude("PocketTool", s3d.rect(INNER_W, INNER_H, chamfer=CHAMFER_DIST), CUTTER_HEIGHT)
pocket_tool = s3d.at(pocket_tool, z=-CUTTER_EXTRA)
s3d.cut(base, pocket_tool)
vent_tool = s3d.extrude("VentTool", s3d.rect(VENT_SLOT_W, VENT_SLOT_H), VENT_DEPTH + 2 * CUTTER_EXTRA)
vent_tools = s3d.at(vent_tool, z=-CUTTER_EXTRA, on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING_X, VENT_SPACING_Y))
s3d.cut(base, vent_tools)
lip_outer = s3d.extrude("Lip", s3d.rect(LIP_OUTER_W, LIP_OUTER_H), LIP_TOTAL_HEIGHT)
lip_inner = s3d.extrude("LipOpening", s3d.rect(LENGTH, WIDTH), LIP_TOTAL_HEIGHT + 2 * CUTTER_EXTRA)
lip_inner = s3d.at(lip_inner, z=-CUTTER_EXTRA)
s3d.cut(lip_outer, lip_inner)
lip = s3d.at(lip_outer, z=LIP_BOTTOM)
s3d.join(base, lip)