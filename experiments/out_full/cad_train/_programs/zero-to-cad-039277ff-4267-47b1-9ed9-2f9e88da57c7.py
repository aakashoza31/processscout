import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
GUSSET_WIDTH = 8.0
GUSSET_HEIGHT = 7.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 0.5
RIB_RADIUS = 15.0
RIB_HEIGHT = 3.0
RIB_OVERLAP = 0.5
HOLE_DIAMETER = 6.0
HOLE_SPACING = 30.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = 2.5
SLOT_SPACING = 20.0

body = s3d.extrude("BasePlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
gusset_outer = s3d.extrude("GussetOuter", s3d.rect(PLATE_LENGTH + 2 * GUSSET_WIDTH, PLATE_WIDTH + 2 * GUSSET_WIDTH, r=FILLET_RADIUS), GUSSET_HEIGHT)
gusset_inner = s3d.extrude("GussetOpening", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=FILLET_RADIUS), GUSSET_HEIGHT + PLATE_THICKNESS)
gusset = s3d.cut(gusset_outer, gusset_inner)
body = s3d.join(body, gusset)
rib = s3d.at(s3d.cylinder("CentralRib", 2 * RIB_RADIUS, RIB_HEIGHT), z=PLATE_THICKNESS - RIB_OVERLAP)
body = s3d.join(body, rib)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING))
slot_tool = s3d.extrude("ClearanceSlot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SLOT_DEPTH + PLATE_THICKNESS)
slot_tool = s3d.at(slot_tool, z=2.5)
body = s3d.cut(body, s3d.at(slot_tool, on=s3d.grid(2, 1, SLOT_SPACING)))