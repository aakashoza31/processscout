import sand3d as s3d
KNOB_WIDTH = 60.0
KNOB_HEIGHT = 30.0
KNOB_DEPTH = 15.0
WALL_THICKNESS = 2.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 25.0
FILLET_RADIUS = 1.0
CHAMFER_DIST = 0.1
KNURL_PITCH = 5.0
KNURL_HEIGHT = 1.5
KNURL_CYL_DIA = 2.0
outer = s3d.extrude("knob", s3d.rect(KNOB_WIDTH, KNOB_HEIGHT, r=FILLET_RADIUS), KNOB_DEPTH)
cavity = s3d.at(s3d.extrude("cavity", s3d.rect(KNOB_WIDTH - 2*WALL_THICKNESS, KNOB_HEIGHT - 2*WALL_THICKNESS), KNOB_DEPTH + 2*WALL_THICKNESS), z=-WALL_THICKNESS)
s3d.cut(outer, cavity)
slot_depth = WALL_THICKNESS * 1.1
slot = s3d.at(s3d.box("slot", slot_depth, SLOT_LENGTH, SLOT_WIDTH), x=KNOB_WIDTH/2-slot_depth/2, z=KNOB_DEPTH/2)
s3d.cut(outer, slot)
def knurl_cut(x, z):
    tool = s3d.at(s3d.cylinder("knurl", KNURL_CYL_DIA, KNURL_HEIGHT + WALL_THICKNESS), x=x, y=KNOB_HEIGHT/2, z=z, rx=90)
    s3d.cut(outer, tool)
knurl_cut(-5.5, 4.5)
knurl_cut(-5.5, 9.5)
knurl_cut(-0.5, 4.5)
knurl_cut(-0.5, 9.5)