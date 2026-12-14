import sand3d as s3d

R_SMALL = 15
R_LARGE = 25
L_SMALL = 30
L_LARGE = 40
FILLET_RADIUS = 2
RIB_THICKNESS = 4
RIB_WIDTH = 8
RIB_COUNT = 6
HOLE_DIA = 10
TOTAL_LENGTH = L_SMALL + L_LARGE

body = s3d.cylinder("small_section", R_SMALL * 2, L_SMALL)
large = s3d.at(s3d.cylinder("large_section", R_LARGE * 2, L_LARGE), z=L_SMALL)
s3d.join(body, large)
s3d.fillet(body, FILLET_RADIUS, edges="large_section.bottom")
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_WIDTH, TOTAL_LENGTH), x=R_LARGE - RIB_THICKNESS / 2)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, 0))
s3d.join(body, ribs)
s3d.hole(body, HOLE_DIA)
