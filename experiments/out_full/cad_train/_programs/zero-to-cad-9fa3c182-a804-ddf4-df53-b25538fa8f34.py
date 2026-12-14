import sand3d as s3d

OUTER_SIZE = 80.0
FLANGE_THICKNESS = 8.0
LIP_SIZE = 30.0
LIP_HEIGHT = 6.0
SKIRT_HEIGHT = 30.0
SHELL_THICKNESS = 2.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 6.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 4.0

INNER_SIZE = OUTER_SIZE - 2 * SHELL_THICKNESS
SKIRT_BOTTOM = -SKIRT_HEIGHT
SKIRT_TOTAL_HEIGHT = SKIRT_HEIGHT + FLANGE_THICKNESS
INNER_TOP = FLANGE_THICKNESS - SHELL_THICKNESS

skirt = s3d.extrude("skirt", s3d.rect(OUTER_SIZE, OUTER_SIZE, chamfer=CHAMFER_SIZE), SKIRT_TOTAL_HEIGHT)
skirt = s3d.at(skirt, z=SKIRT_BOTTOM)
cavity = s3d.extrude("skirt cavity", s3d.rect(INNER_SIZE, INNER_SIZE), SKIRT_HEIGHT + SHELL_THICKNESS)
cavity = s3d.at(cavity, z=SKIRT_BOTTOM)
skirt = s3d.cut(skirt, cavity)
flange = s3d.box("base flange", OUTER_SIZE, OUTER_SIZE, FLANGE_THICKNESS)
# box starts at zero; place its bottom at z=0
flange = s3d.at(flange, z=0)
skirt = s3d.join(skirt, flange)
lip = s3d.box("central lip", LIP_SIZE, LIP_SIZE, LIP_HEIGHT)
lip = s3d.at(lip, z=FLANGE_THICKNESS)
skirt = s3d.join(skirt, lip)
rib = s3d.box("underside rib", RIB_WIDTH, OUTER_SIZE, RIB_THICKNESS)
rib = s3d.at(rib, z=SKIRT_BOTTOM)
rib_cross = s3d.box("cross underside rib", OUTER_SIZE, RIB_WIDTH, RIB_THICKNESS)
rib_cross = s3d.at(rib_cross, z=SKIRT_BOTTOM)
skirt = s3d.join(skirt, rib, rib_cross)
s3d.hole(skirt, HOLE_DIAMETER, depth=FLANGE_THICKNESS + LIP_HEIGHT)