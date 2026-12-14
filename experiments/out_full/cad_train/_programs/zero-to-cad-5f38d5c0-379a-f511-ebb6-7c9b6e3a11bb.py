import sand3d as s3d

HUB_RADIUS = 20
HUB_HEIGHT = 8
LEG_WIDTH = 6
LEG_LENGTH = 30
LEG_OFFSET_X = 19.8

hub = s3d.cylinder("hub", HUB_RADIUS * 2, HUB_HEIGHT)
leg = s3d.at(s3d.box("leg", LEG_WIDTH, LEG_LENGTH, HUB_HEIGHT), x=LEG_OFFSET_X)
s3d.join(hub, leg)
