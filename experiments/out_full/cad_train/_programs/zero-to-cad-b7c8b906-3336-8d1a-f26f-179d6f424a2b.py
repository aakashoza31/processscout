import sand3d as s3d

LENGTH = 80.0
WIDTH = 40.0
THICKNESS = 10.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 48.0
RECESS_RADIUS = 12.0
RECESS_DEPTH = 6.0
HOLE_DIA = 5.0
HOLE_DEPTH = 8.0
FILLET_RAD = 0.2
RIB_THICK = 4.0
RIB_HEIGHT = 2.0
RIB_COUNT = 3
TAB_LENGTH = 12.0
TAB_HOLE_DIA = 5.0
TAB_HOLE_DEPTH = 7.0

RIB_SPACING = (WIDTH - RIB_THICK) / (RIB_COUNT + 1)
HOLE_SPACING = 2 * RECESS_RADIUS / 2.5
TAB_OFFSET = LENGTH / 2 - TAB_LENGTH / 2
TOP_Z = THICKNESS + RIB_HEIGHT

part = s3d.box("Part", LENGTH, WIDTH, THICKNESS)
slot = s3d.extrude("slot tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS + RIB_HEIGHT + 2.0, both=True)
s3d.cut(part, s3d.at(slot, z=THICKNESS / 2))
ribs = s3d.at(s3d.box("rib", RIB_THICK, LENGTH - 20.0, RIB_HEIGHT), on=s3d.grid(RIB_COUNT, 1, RIB_SPACING), z=THICKNESS)
s3d.join(part, ribs)
s3d.hole(part, 2 * RECESS_RADIUS, depth=RECESS_DEPTH, on=(0, 0, TOP_Z))
s3d.hole(part, HOLE_DIA, depth=HOLE_DEPTH, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING).move(z=TOP_Z))
tabs = s3d.at(s3d.box("tab cutter", TAB_HOLE_DIA, TAB_HOLE_DIA, TAB_HOLE_DEPTH), on=[s3d.Frame((TAB_OFFSET, 0, TOP_Z - TAB_HOLE_DEPTH)), s3d.Frame((-TAB_OFFSET, 0, TOP_Z - TAB_HOLE_DEPTH))])
s3d.cut(part, tabs)
s3d.fillet(part, FILLET_RAD, edges="bottom")