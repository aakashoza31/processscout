import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 50.0
COVER_THICKNESS = 12.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 2.0
HOLE_DIAMETER = 8.0
HOLE_OFFSET = 15.0
COUNTERBORE_DIAMETER = 12.0
COUNTERBORE_DEPTH = 3.0
THREAD_ENTRY_CHAMFER = 0.2
RIB_WIDTH = 8.0
RIB_HEIGHT = 4.0
RIB_SPACING = 12.0
RIB_COUNT = 6

cover = s3d.extrude("Cover", s3d.circle(OUTER_DIAMETER), COVER_THICKNESS)
s3d.hole(cover, INNER_DIAMETER, depth=COVER_THICKNESS)
groove_outer_diameter = OUTER_DIAMETER - 1.6
groove_inner_diameter = groove_outer_diameter - 2 * GROOVE_WIDTH
groove = s3d.tube("Groove tool", groove_outer_diameter, groove_inner_diameter, GROOVE_DEPTH)
groove = s3d.at(groove, z=COVER_THICKNESS - GROOVE_DEPTH)
s3d.cut(cover, groove)
rib_radius = INNER_DIAMETER / 2 + RIB_SPACING
rib = s3d.extrude("Radial rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), COVER_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_radius), z=0)
s3d.join(cover, ribs)
s3d.chamfer(cover, THREAD_ENTRY_CHAMFER, edges="top")