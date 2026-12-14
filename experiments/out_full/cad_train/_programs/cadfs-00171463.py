import sand3d as s3d

CENTER_SPACING = 35.0
HALF_SPACING = CENTER_SPACING / 2
BAR_WIDTH = 4.0
END_RADIUS = 2.5
HOLE_RADIUS = 0.5
THICKNESS = 3.0

link = s3d.extrude("Link", s3d.rect(CENTER_SPACING, BAR_WIDTH), THICKNESS)
ends = s3d.at(s3d.cylinder("End pad", 2 * END_RADIUS, THICKNESS), on=s3d.grid(2, 1, CENTER_SPACING))
s3d.join(link, ends)
s3d.hole(link, 2 * HOLE_RADIUS, on=s3d.grid(2, 1, CENTER_SPACING))