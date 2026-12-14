import sand3d as s3d

PLATE_X = 80
PLATE_Y = 60
PLATE_Z = 10
TAB_X = 15
TAB_Y = 20
RIB_X = 4
RIB_Y = 30
RIB_Z = 5
HOLE_D = 4
RIB_SPACING = 22
HOLE_SPACING = 40

plate = s3d.extrude("plate", s3d.rect(PLATE_X, PLATE_Y), PLATE_Z)
tab = s3d.at(s3d.box("tab", TAB_X, TAB_Y, PLATE_Z), x=-(PLATE_X + TAB_X) / 2)
s3d.join(plate, tab)
ribs = s3d.at(s3d.box("rib", RIB_X, RIB_Y, RIB_Z), on=s3d.grid(2, 1, RIB_SPACING), z=PLATE_Z)
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_D, on=s3d.grid(2, 1, HOLE_SPACING).move(y=0))