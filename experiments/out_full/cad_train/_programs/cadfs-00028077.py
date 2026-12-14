import sand3d as s3d

OUTER_DIAMETER = 44.5
INNER_DIAMETER = 38.5
EXTRUSION_DEPTH = 3098.8

sleeve = s3d.extrude("AnnularExtrusion", s3d.circle(OUTER_DIAMETER), EXTRUSION_DEPTH)
s3d.hole(sleeve, INNER_DIAMETER)
