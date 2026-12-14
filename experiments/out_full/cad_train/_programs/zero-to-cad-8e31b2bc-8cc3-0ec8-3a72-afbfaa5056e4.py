import sand3d as s3d

CHANNEL_LENGTH = 80
WEB_HEIGHT = 60
WEB_THICKNESS = 8
FLANGE_WIDTH = 30
FLANGE_THICKNESS = 12
OVERLAP = 2

flange_center_y = -WEB_THICKNESS / 2 + FLANGE_WIDTH / 2 - OVERLAP
web = s3d.at(s3d.box("Web", CHANNEL_LENGTH, WEB_THICKNESS, WEB_HEIGHT), y=-FLANGE_WIDTH / 2)
top_flange = s3d.at(s3d.box("Top Flange", CHANNEL_LENGTH, FLANGE_WIDTH, FLANGE_THICKNESS), y=flange_center_y-FLANGE_WIDTH/2, z=WEB_HEIGHT+FLANGE_THICKNESS)
bottom_flange = s3d.at(s3d.box("Bottom Flange", CHANNEL_LENGTH, FLANGE_WIDTH, FLANGE_THICKNESS), y=flange_center_y-FLANGE_WIDTH/2, z=0)
s3d.join(web, top_flange, bottom_flange)