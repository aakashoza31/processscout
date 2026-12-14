import sand3d as s3d

INNER_DIA = 20.0
OUTER_DIA = 40.0
COLLAR_HEIGHT = 15.0
KNOB_HEIGHT = 8.0
KNOB_RADIUS = 12.0
CHAMFER_DIST = 0.5
SET_SCREW_HEAD_DIA = 6.0
SET_SCREW_DEPTH = 5.0
SET_SCREW_HEAD_DEPTH = 2.0
POCKET_WIDTH = 5.0
POCKET_DEPTH = 10.0
POCKET_OFFSET_HEIGHT = 7.0

base = s3d.tube("collar", OUTER_DIA, INNER_DIA, COLLAR_HEIGHT)
knob = s3d.cylinder("knob", KNOB_RADIUS * 2, KNOB_HEIGHT)
s3d.chamfer(knob, CHAMFER_DIST, edges="top")
knob = s3d.at(knob, z=COLLAR_HEIGHT)
s3d.join(base, knob)

pocket = s3d.box("screw_pocket", POCKET_WIDTH, POCKET_DEPTH, SET_SCREW_DEPTH)
pocket = s3d.at(pocket, x=OUTER_DIA / 2, z=POCKET_OFFSET_HEIGHT)
head = s3d.cylinder("screw_head", SET_SCREW_HEAD_DIA, SET_SCREW_HEAD_DEPTH)
head = s3d.at(head, x=OUTER_DIA / 2, z=POCKET_OFFSET_HEIGHT + SET_SCREW_DEPTH)
s3d.join(pocket, head)
s3d.cut(base, pocket)