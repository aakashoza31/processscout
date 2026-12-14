import sand3d as s3d

BAR_LENGTH = 774.7
BAR_WIDTH = 88.9
BAR_HEIGHT = 38.1

bar = s3d.extrude("ExtrudedRectangle", s3d.rect(BAR_LENGTH, BAR_WIDTH), BAR_HEIGHT)