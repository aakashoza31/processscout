import sand3d as s3d

BAR_LENGTH = 50.0
BAR_HEIGHT = 4.0
EXTRUSION_DEPTH = 4.0
EXTRUSION_OFFSET = 25.0
FILLET_RADIUS = 2.0

bar = s3d.extrude("ParametricBar", s3d.rect(BAR_LENGTH, BAR_HEIGHT), EXTRUSION_DEPTH)
bar = s3d.transform(bar, x=0, y=0, z=0, rx=90)
bar = s3d.fillet(bar, FILLET_RADIUS, edges="side")
bar = s3d.at(bar, x=0, y=0, z=0)