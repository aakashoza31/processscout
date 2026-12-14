import sand3d as s3d
PLATE_LENGTH = 31.02 - (-26.13)
PLATE_WIDTH = 4.88 - (-14.17)
PLATE_THICKNESS = 6.35
EDGE_RADIUS = 5.08
ENGRAVING_DEPTH = 2.54
TEXT_HEIGHT = 8.0
plate = s3d.extrude("Engraved plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.fillet(plate, EDGE_RADIUS, edges="all")
text_tool = s3d.extrude("Engraving cutter", s3d.text("chris", TEXT_HEIGHT), ENGRAVING_DEPTH)
text_tool = s3d.at(text_tool, z=PLATE_THICKNESS - ENGRAVING_DEPTH)
s3d.cut(plate, text_tool)