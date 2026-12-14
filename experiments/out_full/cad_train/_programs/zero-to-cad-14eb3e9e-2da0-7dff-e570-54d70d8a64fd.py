import sand3d as s3d

OUTER_RADIUS_BOTTOM = 30
OUTER_RADIUS_TOP = 35
TOTAL_HEIGHT = 80
STEP1_H = 30
STEP2_H = 55
INNER_RADIUS_BOTTOM = 15
INNER_RADIUS_STEP1 = 18
INNER_RADIUS_STEP2 = 22
INNER_RADIUS_TOP = 20
FILLET_RADIUS = 2
MOUNTING_HOLE_DIA = 5
MOUNTING_HOLE_SPACING = 25
TAB_DEPTH = 8
TAB_HEIGHT = 20
SLOT_WIDTH = 4
SLOT_HEIGHT = 12
SLOT_DEPTH = 6

outer = s3d.loft("Outer",
    s3d.at(s3d.circle(OUTER_RADIUS_BOTTOM * 2), z=0),
    s3d.at(s3d.circle(OUTER_RADIUS_BOTTOM * 2), z=STEP1_H),
    s3d.at(s3d.circle(OUTER_RADIUS_TOP * 2), z=STEP2_H),
    s3d.at(s3d.circle(OUTER_RADIUS_TOP * 2), z=TOTAL_HEIGHT))
inner = s3d.loft("Inner",
    s3d.at(s3d.circle(INNER_RADIUS_BOTTOM * 2), z=0),
    s3d.at(s3d.circle(INNER_RADIUS_STEP1 * 2), z=STEP1_H),
    s3d.at(s3d.circle(INNER_RADIUS_STEP2 * 2), z=STEP2_H),
    s3d.at(s3d.circle(INNER_RADIUS_TOP * 2), z=TOTAL_HEIGHT))
shell = s3d.cut(outer, inner)
s3d.fillet(shell, FILLET_RADIUS, edges="all")
tab = s3d.at(s3d.box("SideTab", TAB_DEPTH, TAB_HEIGHT, TOTAL_HEIGHT - STEP2_H), x=OUTER_RADIUS_TOP + TAB_DEPTH / 2, z=STEP2_H)
slot = s3d.at(s3d.box("VentSlot", SLOT_DEPTH, SLOT_HEIGHT, SLOT_WIDTH), x=OUTER_RADIUS_TOP - SLOT_DEPTH / 2, z=TOTAL_HEIGHT / 2 - SLOT_WIDTH / 2)
s3d.cut(shell, slot)
s3d.hole(shell, MOUNTING_HOLE_DIA, on=s3d.grid(2, 2, MOUNTING_HOLE_SPACING, MOUNTING_HOLE_SPACING), depth=TOTAL_HEIGHT + FILLET_RADIUS * 2)