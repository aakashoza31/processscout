import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 8.0
SLOT_LENGTH = 45.0
SLOT_WIDTH = 6.0
SLOT_SPACING = 30.0
GUSSET_HEIGHT = 50.0
GUSSET_THICKNESS = 4.0
CHAMFER_DISTANCE = 2.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_THICKNESS, PLATE_HEIGHT)
slot_tool = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), 2 * PLATE_THICKNESS, both=True)
slot_frames = s3d.grid(2, 1, SLOT_SPACING).move(z=PLATE_HEIGHT / 2)
s3d.cut(plate, s3d.at(slot_tool, on=slot_frames, rx=90))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side")
gusset_profile = s3d.poly([(-GUSSET_HEIGHT/2, -PLATE_THICKNESS/2), (GUSSET_HEIGHT/2, -PLATE_THICKNESS/2), (GUSSET_HEIGHT/2, PLATE_THICKNESS/2), (0, PLATE_THICKNESS/2)])
gusset = s3d.extrude("Gusset", gusset_profile, GUSSET_THICKNESS)
gusset = s3d.at(gusset, x=-PLATE_WIDTH/2-GUSSET_THICKNESS, y=0, z=PLATE_HEIGHT/2, ry=90)
s3d.join(plate, gusset)