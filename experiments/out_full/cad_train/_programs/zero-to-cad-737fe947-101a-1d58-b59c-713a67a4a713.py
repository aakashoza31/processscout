import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 4.0
COUNTERBORE_DIA = 8.0
HOLE_DIA = 4.0
COUNTERBORE_DEPTH = 2.0
CHAMFER_SIZE = 0.5
TAB_LENGTH = 12.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = LEAF_THICKNESS * 0.8
RIB_WIDTH = LEAF_WIDTH * 0.1
RIB_LENGTH = LEAF_LENGTH * 0.25
HOLE_SPACING = LEAF_LENGTH / 4.0

leaf = s3d.extrude("Leaf", s3d.rect(LEAF_LENGTH, LEAF_WIDTH), LEAF_THICKNESS)
leaf = s3d.at(leaf, rx=90, x=6.0, y=2.0, z=15.0)
s3d.chamfer(leaf, CHAMFER_SIZE)
# Source cutters occupy y=-4..0; their counterbores open on the negative-Y face.
frames = [s3d.Frame((x - 34.0, -2.0, 15.0), normal=(0, -1, 0), up=(0, 0, 1))
          for x in (HOLE_SPACING, LEAF_LENGTH / 2, LEAF_LENGTH - HOLE_SPACING)]
s3d.hole(leaf, HOLE_DIA, on=frames, depth=LEAF_THICKNESS, cbore=(COUNTERBORE_DIA, COUNTERBORE_DEPTH))

tab = s3d.extrude("Mounting tab", s3d.rect(TAB_LENGTH, LEAF_WIDTH), LEAF_THICKNESS)
tab = s3d.at(tab, rx=90, x=-40.0, y=2.0, z=15.0)
s3d.join(leaf, tab)
slot = s3d.extrude("Tab slot", s3d.rect(TAB_LENGTH / 2, LEAF_THICKNESS * 0.8), LEAF_THICKNESS)
slot = s3d.at(slot, rx=90, x=-40.0, y=2.0, z=15.0)
s3d.cut(leaf, slot)
rib = s3d.box("Reinforcement rib", RIB_LENGTH, RIB_HEIGHT, RIB_WIDTH)
rib = s3d.at(rib, x=6.0, y=-3.6, z=15.0)
s3d.join(leaf, rib)