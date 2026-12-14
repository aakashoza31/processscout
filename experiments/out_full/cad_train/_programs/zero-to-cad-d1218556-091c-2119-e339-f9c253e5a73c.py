import sand3d as s3d
import math

HUB_OUTER_RADIUS = 40
FLANGE_THICKNESS = 8
HUB_THICKNESS = 15
TOTAL_THICKNESS = HUB_THICKNESS + FLANGE_THICKNESS
BORE_DIAMETER = 20
TOOTH_COUNT = 12
TOOTH_DEPTH = 5
RING_INNER_RADIUS = HUB_OUTER_RADIUS - FLANGE_THICKNESS
PITCH = 2 * math.pi * RING_INNER_RADIUS / TOOTH_COUNT
SLOT_WIDTH = PITCH * 0.4
TAB_WIDTH = 10
TAB_HEIGHT = 6

base = s3d.cylinder("base", 2 * HUB_OUTER_RADIUS, TOTAL_THICKNESS)
s3d.hole(base, BORE_DIAMETER)
slot_center_radius = RING_INNER_RADIUS - TOOTH_DEPTH / 2
slot = s3d.box("slot", TOOTH_DEPTH, SLOT_WIDTH, TOTAL_THICKNESS + FLANGE_THICKNESS)
s3d.cut(base, s3d.at(slot, on=s3d.ring(TOOTH_COUNT, slot_center_radius)))
tab_center_radius = HUB_OUTER_RADIUS
tab = s3d.box("tab", TAB_HEIGHT, FLANGE_THICKNESS, TAB_WIDTH)
tab = s3d.at(tab, z=TOTAL_THICKNESS - TAB_WIDTH / 2)
s3d.join(base, s3d.at(tab, on=s3d.ring(4, tab_center_radius)))