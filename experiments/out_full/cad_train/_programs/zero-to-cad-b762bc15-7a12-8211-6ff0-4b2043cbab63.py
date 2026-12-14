import sand3d as s3d

FLANGE_LENGTH = 80.0
FLANGE_WIDTH = 50.0
FLANGE_THICKNESS = 8.0
TAPER_CHAMFER = 2.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 20.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 2.0
RIB_OFFSET = 10.0

flange = s3d.extrude("flange", s3d.rect(FLANGE_LENGTH, FLANGE_WIDTH, chamfer=TAPER_CHAMFER), FLANGE_THICKNESS)
s3d.fillet(flange, FILLET_RADIUS, edges="top")
s3d.hole(flange, HOLE_DIAMETER, on=s3d.grid(4, 1, HOLE_SPACING))
rib_length = FLANGE_LENGTH - 2 * RIB_OFFSET
clearance = FLANGE_THICKNESS / 10
rib_depth = RIB_HEIGHT + clearance
rib = s3d.at(s3d.box("underside_recess_tool", rib_length, RIB_THICKNESS, rib_depth), z=-clearance)
s3d.cut(flange, rib)