import sand3d as s3d

FLANGE_LENGTH = 80.0
FLANGE_WIDTH = 60.0
FLANGE_THICKNESS = 8.0
RIB_HEIGHT = 20.0
RIB_THICKNESS = 4.0
FILLET_RADIUS = 4.0
HOLE_DIAMETER = 7.0
HOLE_SPACING = 40.0
CHAMFER_DIST = 0.5
SLOT_WIDTH = 6.0
SLOT_SPACING = 12.0

base = s3d.at(s3d.extrude("Flange", s3d.rect(FLANGE_LENGTH, FLANGE_WIDTH, r=FILLET_RADIUS), FLANGE_THICKNESS), y=RIB_HEIGHT / 2)
rib = s3d.at(s3d.box("Rib", FLANGE_LENGTH, RIB_HEIGHT, RIB_THICKNESS), y=-FLANGE_WIDTH / 2, z=(FLANGE_THICKNESS - RIB_THICKNESS) / 2)
slot_tool = s3d.box("Cooling slot", SLOT_WIDTH, RIB_THICKNESS + 0.2, RIB_THICKNESS + 2.0)
slot_frames = s3d.grid(4, 1, SLOT_SPACING).move(x=-FLANGE_LENGTH / 2 + SLOT_SPACING * 2.5, y=-FLANGE_WIDTH / 2, z=FLANGE_THICKNESS / 2)
s3d.cut(rib, s3d.at(slot_tool, on=slot_frames))
s3d.join(base, rib)
hole_offset = (FLANGE_LENGTH - HOLE_SPACING) / 2
s3d.hole(base, HOLE_DIAMETER, on=[(-hole_offset, -hole_offset + RIB_HEIGHT / 2), (-hole_offset, hole_offset + RIB_HEIGHT / 2), (hole_offset, -hole_offset + RIB_HEIGHT / 2), (hole_offset, hole_offset + RIB_HEIGHT / 2)])
s3d.chamfer(base, CHAMFER_DIST, edges="top")