import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
FLANGE_LENGTH = 30.0
FLANGE_WIDTH = 10.0
FLANGE_THICKNESS = 5.0
FLANGE_INSET = 2.0
FLANGE_EMBED = 1.0

block = s3d.box("Block", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
flange_x = (BLOCK_LENGTH - FLANGE_LENGTH) / 2 - FLANGE_INSET
flange_y = (BLOCK_WIDTH - FLANGE_WIDTH) / 2 - FLANGE_INSET
flange_extrusion = FLANGE_THICKNESS + FLANGE_EMBED
flange_center_z = BLOCK_HEIGHT - FLANGE_EMBED + flange_extrusion / 2
flange = s3d.at(s3d.box("Flange", FLANGE_LENGTH, FLANGE_WIDTH, flange_extrusion), x=flange_x, y=flange_y, z=flange_center_z - flange_extrusion / 2)
s3d.join(block, flange)