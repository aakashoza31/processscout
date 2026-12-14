import sand3d as s3d

BAR_WIDTH = 50.8
BAR_LENGTH = 806.45
FILLET_RADIUS = 5.08
END_TAPER = BAR_WIDTH

bar = s3d.extrude("bar", s3d.rect(BAR_WIDTH, BAR_WIDTH, r=FILLET_RADIUS), BAR_LENGTH)
bar = s3d.at(bar, ry=90, x=-BAR_LENGTH / 2, z=BAR_WIDTH / 2)
bar = s3d.split(bar, s3d.Frame((BAR_LENGTH / 2 - END_TAPER / 2, 0, BAR_WIDTH / 2), normal=(1, -1, 0)), keep="below")