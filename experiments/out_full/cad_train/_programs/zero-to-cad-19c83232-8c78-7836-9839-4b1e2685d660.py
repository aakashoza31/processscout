import sand3d as s3d
KNOB_OUTER_RADIUS = 30.0
KNOB_BASE_THICKNESS = 12.0
KNOB_TAB_WIDTH = 10.0
KNOB_TAB_HEIGHT = 6.0
RIB_RADIAL_OFFSET = 3.0
RIB_HEIGHT = 4.0
HEX_FLAT_TO_FLAT = 6.0
HEX_DEPTH = 5.0
OUTER_CHAMFER = 1.0
CENTER_HOLE_DIAMETER = 4.0

base = s3d.cylinder("Knob", KNOB_OUTER_RADIUS * 2, KNOB_BASE_THICKNESS)
tab = s3d.at(s3d.box("tab", KNOB_TAB_WIDTH, KNOB_TAB_HEIGHT, KNOB_BASE_THICKNESS), z=0)
s3d.join(base, tab)
rib = s3d.at(s3d.cylinder("rib", 2 * (KNOB_OUTER_RADIUS - RIB_RADIAL_OFFSET), RIB_HEIGHT), z=KNOB_BASE_THICKNESS)
s3d.join(base, rib)
s3d.hole(base, CENTER_HOLE_DIAMETER)
s3d.pocket(base, s3d.polygon(6, HEX_FLAT_TO_FLAT / 0.866), depth=HEX_DEPTH, on=base.face("top"))