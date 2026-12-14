import sand3d as s3d

HALF_WIDTH = 250
HALF_DEPTH = 150
EXTRUSION_OFFSET = 25
TOP_HALF_THICKNESS = 10
LEG_THICKNESS = 20
LEG_BOTTOM = -260
APRON_BOTTOM = -185
APRON_DEPTH = 20

z_min = EXTRUSION_OFFSET - HALF_DEPTH
z_max = EXTRUSION_OFFSET + HALF_DEPTH
height = z_max - z_min

top = s3d.at(s3d.box("Top", 2 * HALF_WIDTH, 2 * TOP_HALF_THICKNESS, height), y=125)
side_depth = -TOP_HALF_THICKNESS - LEG_BOTTOM
side_y = (LEG_BOTTOM - TOP_HALF_THICKNESS) / 2 + 125
left = s3d.at(s3d.box("Left side", LEG_THICKNESS, side_depth, height), x=-HALF_WIDTH + LEG_THICKNESS / 2, y=side_y)
right = s3d.at(s3d.box("Right side", LEG_THICKNESS, side_depth, height), x=HALF_WIDTH - LEG_THICKNESS / 2, y=side_y)
apron_depth = -TOP_HALF_THICKNESS - APRON_BOTTOM
apron = s3d.at(s3d.box("Rear apron", 2 * (HALF_WIDTH - LEG_THICKNESS), apron_depth, APRON_DEPTH), y=(APRON_BOTTOM - TOP_HALF_THICKNESS) / 2 + 125, z=EXTRUSION_OFFSET - APRON_DEPTH / 2 - z_min)
s3d.join(top, left, right, apron)