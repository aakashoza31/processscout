import sand3d as s3d
POST_WIDTH = 46.0
POST_DEPTH = 25.0
POST_HEIGHT = 135.0
BASE_HEIGHT = 4.0
LONG_FOOT_LENGTH = 245.0
CROSS_FOOT_LENGTH = 180.0
GUSSET_THICKNESS = 7.0
GUSSET_REACH = 90.0
GUSSET_HEIGHT = 70.0
WALL = 5.0
CHANNEL_HEIGHT = 55.0
LOWER_HEIGHT = POST_HEIGHT - CHANNEL_HEIGHT
CHANNEL_BOTTOM = POST_HEIGHT - CHANNEL_HEIGHT
OVERLAP = 0.5
feet = s3d.box("feet", LONG_FOOT_LENGTH, POST_DEPTH, BASE_HEIGHT)
cross = s3d.box("cross foot", POST_WIDTH, CROSS_FOOT_LENGTH, BASE_HEIGHT)
lower = s3d.at(s3d.box("lower upright", POST_WIDTH, POST_DEPTH, LOWER_HEIGHT), z=BASE_HEIGHT-OVERLAP)
inner_width = POST_WIDTH - 2 * WALL
channel_profile = [(-POST_WIDTH/2,0),(POST_WIDTH/2,0),(POST_WIDTH/2,CHANNEL_HEIGHT),(inner_width/2,CHANNEL_HEIGHT),(inner_width/2,WALL),(-inner_width/2,WALL),(-inner_width/2,CHANNEL_HEIGHT),(-POST_WIDTH/2,CHANNEL_HEIGHT)]
channel = s3d.extrude("upper channel", s3d.poly(channel_profile), POST_DEPTH)
channel = s3d.at(channel, rx=90, y=POST_DEPTH/2, z=BASE_HEIGHT+CHANNEL_BOTTOM-OVERLAP)
def web(side, y):
    profile = [(side*POST_WIDTH/2,0),(side*GUSSET_REACH,0),(side*POST_WIDTH/2,GUSSET_HEIGHT)]
    part = s3d.extrude("reinforcing web", s3d.poly(profile), GUSSET_THICKNESS)
    return s3d.at(part, rx=90, y=y, z=BASE_HEIGHT)
webs = [web(-1,-POST_DEPTH/2+OVERLAP),web(1,-POST_DEPTH/2+OVERLAP),web(-1,POST_DEPTH/2+GUSSET_THICKNESS-OVERLAP),web(1,POST_DEPTH/2+GUSSET_THICKNESS-OVERLAP)]
result = s3d.join(feet, cross, lower, channel, webs)