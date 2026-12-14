import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
FRAME_THICKNESS = 3.0
FRAME_HEIGHT = 8.0

plate = s3d.box("tray", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
outer = s3d.extrude("frame", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), FRAME_HEIGHT - PLATE_THICKNESS, on=plate.face("top"))
inner = s3d.box("opening_tool", PLATE_LENGTH - 2 * FRAME_THICKNESS, PLATE_WIDTH - 2 * FRAME_THICKNESS, FRAME_HEIGHT - PLATE_THICKNESS)
inner = s3d.at(inner, z=PLATE_THICKNESS)
s3d.cut(outer, inner)
s3d.join(plate, outer)