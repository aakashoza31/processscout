import sand3d as s3d

CYLINDER_RADIUS = 2
CYLINDER_DEPTH = 20
BAR_LENGTH = 12
BAR_DEPTH = 4
BAR_BOTTOM_Z = -10.05
BAR_TOP_Z = 9.95
BAR_HEIGHT = BAR_TOP_Z - BAR_BOTTOM_Z
BAR_CENTER_Z = (BAR_BOTTOM_Z + BAR_TOP_Z) / 2

cylinder = s3d.at(s3d.cylinder("cylinder", 2 * CYLINDER_RADIUS, CYLINDER_DEPTH), x=-BAR_LENGTH / 2 + 1, z=0.0477)
bar = s3d.at(s3d.box("bar", BAR_LENGTH, BAR_DEPTH, BAR_HEIGHT), x=1, z=0)
s3d.join(cylinder, bar)