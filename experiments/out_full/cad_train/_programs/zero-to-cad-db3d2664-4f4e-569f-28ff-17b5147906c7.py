import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS = 15.0
HOUSING_LENGTH = 60.0
RIB_SPAN = 2.0
RIB_THICKNESS = 3.0
RIB_RADIAL = 6.0
RIB_SPACING = 10.0
RIB_COUNT = 6
TAB_WIDTH = 10.0
TAB_THICKNESS = 4.0
TAB_HEIGHT = 5.0
CHAMFER_TAB = 0.5
START_Z = 5.0

housing = s3d.at(s3d.tube("housing", OUTER_RADIUS * 2, INNER_RADIUS * 2, HOUSING_LENGTH), x=-2.5)
tab = s3d.at(s3d.box("mounting_tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT), x=27.5)
s3d.chamfer(tab, CHAMFER_TAB, edges="all")
s3d.join(housing, tab)

def rib_station(z):
    rib = s3d.box("rib", RIB_RADIAL, RIB_SPAN, RIB_THICKNESS)
    ribs = s3d.at(rib, x=RIB_RADIAL / 2 - 2.5, y=INNER_RADIUS + RIB_RADIAL / 2, z=z - RIB_THICKNESS / 2, on=s3d.ring(4, 0))
    s3d.join(housing, ribs)

rib_station(5.0)
rib_station(15.0)
rib_station(25.0)
rib_station(35.0)
rib_station(45.0)
rib_station(55.0)