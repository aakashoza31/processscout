import sand3d as s3d

LENGTH = 70
BAR_WIDTH = 5
BAR_HEIGHT = 1.5
HUB_DIAMETER = 10
HEIGHT = 2.5

bar = s3d.extrude("bar", s3d.rect(BAR_WIDTH, LENGTH), BAR_HEIGHT)
hub = s3d.cylinder("hub", HUB_DIAMETER, HEIGHT)
s3d.join(bar, hub)